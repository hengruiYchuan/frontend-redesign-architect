#!/usr/bin/env python3
"""
Zero-dependency local Visual Review Canvas server for frontend-redesign-architect.

Features:
- Pure Python 3 stdlib (no pip install, no npm install).
- Binds strictly to 127.0.0.1 with path-traversal protection.
- Scans .redesign-board/board-config.json and versions/v1..vN/manifest.json.
- Saves human pin/box annotations atomically to versions/vN/user-feedback.json.
- Optional --init scaffolding (+ .gitignore safeguard) and --export-static single-file HTML export.
"""

import argparse
import base64
import http.client
import json
import mimetypes
import os
import re
import shutil
import sys
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote, urlparse

SCRIPT_DIR = Path(__file__).resolve().parent
ASSET_HTML = SCRIPT_DIR.parent / "assets" / "review-board.html"


def version_sort_key(name: str):
    m = re.match(r"^v(\d+)$", name.strip().lower())
    return (0, int(m.group(1))) if m else (1, name)


def load_json_safe(path: Path, default):
    if not path.exists():
        return default
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return default


def parse_loopback_proxy(url: str):
    """Allow only loopback http://127.0.0.1:<port> / localhost / [::1] targets."""
    if not isinstance(url, str):
        return None
    raw = url.strip().rstrip("/")
    if not raw:
        return None
    try:
        parsed = urlparse(raw)
    except Exception:
        return None
    if parsed.scheme != "http":
        return None
    host = (parsed.hostname or "").lower()
    if host not in ("127.0.0.1", "localhost", "::1"):
        return None
    if parsed.path not in ("", "/") or parsed.query or parsed.fragment:
        return None
    try:
        port = parsed.port
    except ValueError:
        return None
    if port is None or not (1 <= port <= 65535):
        return None
    return ("127.0.0.1", port)


def resolve_version_prototype(vdir: Path, manifest: dict, board_dir: Path, ver_id: str):
    proxy = parse_loopback_proxy(manifest.get("prototypeProxy", ""))
    if proxy:
        manifest["prototypeProxyValid"] = True
        manifest["prototypeUrl"] = f"/live/{ver_id}/"
        return
    explicit = str(manifest.get("prototypeUrl", "") or "").strip()
    if explicit:
        manifest["prototypeUrl"] = explicit
        return
    if (vdir / "preview-demo.html").is_file():
        manifest["prototypeUrl"] = f"versions/{ver_id}/preview-demo.html"
        return
    if manifest.get("type") != "diagnosis" and (board_dir / "preview-demo.html").is_file():
        manifest["prototypeUrl"] = "preview-demo.html"
        return
    manifest["prototypeUrl"] = ""


def get_proxy_map(board_dir: Path) -> dict:
    """Return {version_id: (loopback_host, port)} for versions declaring prototypeProxy."""
    result = {}
    versions_root = board_dir / "versions"
    if not versions_root.is_dir():
        return result
    dirs = [p for p in versions_root.iterdir() if p.is_dir()]
    dirs.sort(key=lambda p: version_sort_key(p.name))
    for vdir in dirs:
        manifest = load_json_safe(vdir / "manifest.json", None)
        if not isinstance(manifest, dict):
            continue
        proxy = parse_loopback_proxy(manifest.get("prototypeProxy", ""))
        if proxy:
            result[vdir.name] = proxy
    return result


def load_version_mock_api(board_root: Path, ver_id: str):
    if not re.match(r"^[a-zA-Z0-9._-]+$", ver_id):
        return "/api/v1", None
    vdir = (board_root / "versions" / ver_id).resolve()
    if not vdir.is_relative_to(board_root) or not vdir.is_dir():
        return "/api/v1", None
    manifest = load_json_safe(vdir / "manifest.json", None)
    if not isinstance(manifest, dict):
        return "/api/v1", None
    rev = manifest.get("reviewAuth")
    if not isinstance(rev, dict):
        return "/api/v1", None
    mock_rel = str(rev.get("mockApiFile", "") or "").strip()
    if not mock_rel:
        return str(rev.get("apiPrefix", "/api/v1") or "/api/v1").rstrip("/") or "/api/v1", None
    mock_path = (board_root / mock_rel).resolve()
    if not mock_path.is_relative_to(board_root) or not mock_path.is_file():
        return str(rev.get("apiPrefix", "/api/v1") or "/api/v1").rstrip("/") or "/api/v1", None
    mock_doc = load_json_safe(mock_path, None)
    if not isinstance(mock_doc, dict):
        return str(rev.get("apiPrefix", "/api/v1") or "/api/v1").rstrip("/") or "/api/v1", None
    api_prefix = str(rev.get("apiPrefix") or mock_doc.get("apiPrefix") or "/api/v1").rstrip("/") or "/api/v1"
    return api_prefix, mock_doc


def match_mock_api_response(mock_doc: dict, role: str, subpath: str, method: str):
    roles = mock_doc.get("roles") if isinstance(mock_doc.get("roles"), dict) else {}
    role_cfg = roles.get(role) if isinstance(roles.get(role), dict) else None
    shared = mock_doc.get("sharedRoutes") if isinstance(mock_doc.get("sharedRoutes"), list) else []
    role_routes = role_cfg.get("routes") if (role_cfg and isinstance(role_cfg.get("routes"), list)) else []
    candidates = []
    for idx, entry in enumerate(role_routes):
        if isinstance(entry, dict):
            candidates.append((0, idx, entry))
    for idx, entry in enumerate(shared):
        if isinstance(entry, dict):
            candidates.append((1, idx, entry))
    subpath = subpath or "/"
    meth = (method or "GET").upper()
    matched = []
    for prio, idx, entry in candidates:
        prefixes = entry.get("prefixes")
        if isinstance(prefixes, list):
            prefix_list = [str(p) for p in prefixes if isinstance(p, str) and p]
        else:
            p = str(entry.get("prefix", "") or "")
            prefix_list = [p] if p else []
        methods = entry.get("methods")
        if isinstance(methods, list) and methods:
            norm_methods = {str(m).upper() for m in methods}
            if meth not in norm_methods:
                continue
        for p in prefix_list:
            if subpath.startswith(p):
                matched.append((len(p), -prio, -idx, entry))
    if matched:
        matched.sort(key=lambda item: (item[0], item[1], item[2]), reverse=True)
        entry = matched[0][3]
        status = int(entry.get("status", 200))
        if "json" in entry:
            body = json.dumps(entry["json"], ensure_ascii=False).encode("utf-8")
            return status, "application/json; charset=utf-8", body
        if "base64" in entry:
            ctype = str(entry.get("contentType") or "application/octet-stream")
            body = base64.b64decode(entry["base64"])
            return status, ctype, body
    if role_cfg is not None:
        default_fb = [] if meth in ("GET", "HEAD") else {}
        fb_val = role_cfg.get("fallbackGet" if meth in ("GET", "HEAD") else "fallbackWrite", default_fb)
        body = json.dumps(fb_val, ensure_ascii=False).encode("utf-8")
        return 200, "application/json; charset=utf-8", body
    return None


def collect_board_state(board_dir: Path, inline_assets: bool = False):
    config = load_json_safe(
        board_dir / "board-config.json",
        {"projectName": board_dir.parent.name or "Design Review", "subtitle": "视觉评审与增量迭代画板", "screens": [], "edges": []},
    )
    versions_root = board_dir / "versions"
    versions = []
    if versions_root.is_dir():
        dirs = [p for p in versions_root.iterdir() if p.is_dir()]
        dirs.sort(key=lambda p: version_sort_key(p.name))
        for vdir in dirs:
            manifest = load_json_safe(vdir / "manifest.json", None)
            if not isinstance(manifest, dict):
                continue
            manifest.setdefault("id", vdir.name)
            manifest.setdefault("label", vdir.name)
            manifest.setdefault("type", "diagnosis" if vdir.name == "v1" else "redesign")
            manifest.setdefault("screens", {})

            fb_doc = load_json_safe(vdir / "user-feedback.json", {"items": []})
            manifest["userFeedback"] = fb_doc.get("items", []) if isinstance(fb_doc, dict) else []
            resolve_version_prototype(vdir, manifest, board_dir, vdir.name)

            if inline_assets:
                for sid, sdata in manifest.get("screens", {}).items():
                    for key in ("src", "mobileSrc"):
                        rel_src = sdata.get(key, "")
                        if rel_src and not rel_src.startswith(("http://", "https://", "data:")):
                            fpath = (board_dir / rel_src).resolve()
                            if fpath.exists() and fpath.is_file() and fpath.is_relative_to(board_dir.resolve()):
                                mime = mimetypes.guess_type(str(fpath))[0] or "image/png"
                                if mime.startswith("image/"):
                                    b64 = base64.b64encode(fpath.read_bytes()).decode("ascii")
                                    sdata[key] = f"data:{mime};base64,{b64}"
            versions.append(manifest)

    extras = {
        "specimen": "design-specimen.html" if (board_dir / "design-specimen.html").is_file() else "",
        "demo": "preview-demo.html" if (board_dir / "preview-demo.html").is_file() else "",
        "designMd": (board_dir / "DESIGN.md").read_text(encoding="utf-8") if (board_dir / "DESIGN.md").is_file() else "",
        "hasAnyProto": any(bool(v.get("prototypeUrl")) for v in versions),
    }
    return {"config": config, "versions": versions, "extras": extras}


def init_board_dir(board_dir: Path):
    (board_dir / "versions" / "v1" / "screens").mkdir(parents=True, exist_ok=True)
    cfg_path = board_dir / "board-config.json"
    if not cfg_path.exists():
        starter_cfg = {
            "projectName": board_dir.resolve().parent.name or "Project Review",
            "subtitle": "视觉评审与增量迭代画板",
            "screens": [
                {"id": "login", "name": "登录页", "route": "/login", "x": 80, "y": 140, "w": 540, "h": 338},
                {"id": "home", "name": "主工作台", "route": "/", "x": 740, "y": 140, "w": 540, "h": 338},
            ],
            "edges": [{"from": "login", "to": "home", "label": "登录进入"}],
        }
        cfg_path.write_text(json.dumps(starter_cfg, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # Ensure .redesign-board/ is in .gitignore
    gitignore = board_dir.resolve().parent / ".gitignore"
    entry = board_dir.name + "/"
    if gitignore.exists():
        content = gitignore.read_text(encoding="utf-8")
        lines = [ln.strip() for ln in content.splitlines()]
        if entry not in lines and board_dir.name not in lines:
            with gitignore.open("a", encoding="utf-8") as f:
                if content and not content.endswith("\n"):
                    f.write("\n")
                f.write(f"\n# Frontend Redesign Review Board (local only)\n{entry}\n")
    print(f"[OK] Initialized review board directory: {board_dir}")




def delete_version_dir(board_dir: Path, ver_id: str) -> bool:
    if not re.match(r"^[a-zA-Z0-9._-]+$", ver_id):
        return False
    board_root = board_dir.resolve()
    vdir = (board_root / "versions" / ver_id).resolve()
    if not vdir.is_relative_to(board_root / "versions") or not vdir.is_dir():
        return False
    shutil.rmtree(vdir)
    return True


def reset_board_dir(board_dir: Path, keep_v0: bool = False, purge_root: bool = False):
    board_root = board_dir.resolve()
    if not board_root.exists():
        return {"removed": [], "kept": []}
    if purge_root:
        shutil.rmtree(board_root)
        return {"removed": [board_root.name], "kept": []}

    removed, kept = [], []
    versions_root = board_root / "versions"
    if versions_root.is_dir():
        for child in sorted(versions_root.iterdir()):
            if keep_v0 and child.name.lower() == "v0":
                kept.append("versions/v0")
                continue
            if child.is_dir():
                shutil.rmtree(child)
            else:
                child.unlink(missing_ok=True)
            removed.append(f"versions/{child.name}")

    for fname in ("DESIGN.md", "design-specimen.html", "preview-demo.html", "review-snapshot.html"):
        fpath = board_root / fname
        if fpath.is_file():
            fpath.unlink()
            removed.append(fname)

    if not keep_v0:
        cfg = board_root / "board-config.json"
        if cfg.is_file():
            cfg.unlink()
            removed.append("board-config.json")
        assets_dir = board_root / "assets"
        if assets_dir.is_dir():
            shutil.rmtree(assets_dir)
            removed.append("assets/")
    else:
        if (board_root / "board-config.json").is_file():
            kept.append("board-config.json")

    return {"removed": removed, "kept": kept}


def export_static_html(board_dir: Path, out_file: Path):
    if not ASSET_HTML.exists():
        raise FileNotFoundError(f"Missing template: {ASSET_HTML}")
    template = ASSET_HTML.read_text(encoding="utf-8")
    payload = collect_board_state(board_dir, inline_assets=True)
    inject = f"<script>window.__STATIC_BOARD_DATA__ = {json.dumps(payload, ensure_ascii=False)};</script>"
    html = template.replace("<!--__STATIC_DATA_INJECT__-->", inject)
    out_file.parent.mkdir(parents=True, exist_ok=True)
    out_file.write_text(html, encoding="utf-8")
    print(f"[OK] Exported standalone static review board: {out_file}")


def make_handler(board_dir: Path):
    board_root = board_dir.resolve()
    hop_by_hop = {
        "connection",
        "keep-alive",
        "proxy-authenticate",
        "proxy-authorization",
        "te",
        "trailers",
        "transfer-encoding",
        "upgrade",
    }
    strip_resp_headers = hop_by_hop | {
        "content-length",
        "content-encoding",
        "x-frame-options",
        "content-security-policy",
        "content-security-policy-report-only",
    }
    strip_req_headers = hop_by_hop | {
        "host",
        "content-length",
        "accept-encoding",
        "origin",
    }

    class ReviewBoardHandler(BaseHTTPRequestHandler):
        protocol_version = "HTTP/1.1"

        def log_message(self, fmt, *args):
            sys.stderr.write(f"[review-board] {self.address_string()} - {fmt % args}\n")

        def send_json(self, code: int, obj, extra_headers=None):
            body = json.dumps(obj, ensure_ascii=False).encode("utf-8")
            self.send_response(code)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            for k, v in (extra_headers or []):
                self.send_header(k, v)
            self.end_headers()
            if self.command != "HEAD":
                self.wfile.write(body)

        def send_html(self, code: int, body: bytes, extra_headers=None):
            self.send_response(code)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            for k, v in (extra_headers or []):
                self.send_header(k, v)
            self.end_headers()
            if self.command != "HEAD":
                self.wfile.write(body)

        def _parse_cookies(self):
            raw = self.headers.get("Cookie", "")
            cookies = {}
            for part in raw.split(";"):
                if "=" in part:
                    k, v = part.split("=", 1)
                    cookies[k.strip()] = v.strip()
            return cookies

        def _resolve_proxy_ver(self, route: str, proxy_map: dict):
            # 1) Explicit /live/<ver_id> prefix
            m = re.match(r"^/live/([a-zA-Z0-9._-]+)(/.*)?$", route)
            if m and m.group(1) in proxy_map:
                ver_id = m.group(1)
                rest = m.group(2) or "/"
                return ver_id, rest, True
            # 2) Referer /live/<ver_id>/...
            ref = self.headers.get("Referer", "")
            if ref:
                try:
                    ref_path = urlparse(ref).path
                except Exception:
                    ref_path = ""
                rm = re.match(r"^/live/([a-zA-Z0-9._-]+)(/|$)", ref_path)
                if rm and rm.group(1) in proxy_map:
                    return rm.group(1), route, False
            # 3) Cookie __rb_live_ver
            cookies = self._parse_cookies()
            cver = cookies.get("__rb_live_ver", "")
            if cver in proxy_map:
                return cver, route, False
            # 4) Single configured proxy fallback
            if len(proxy_map) == 1:
                only = next(iter(proxy_map))
                return only, route, False
            return None, route, False

        def _proxy_or_404(self, method: str):
            parsed = urlparse(self.path)
            route = parsed.path
            query = parsed.query
            proxy_map = get_proxy_map(board_root)
            if not proxy_map:
                self.send_json(404, {"error": "Not found"})
                return

            ver_id, upstream_path, from_live_prefix = self._resolve_proxy_ver(route, proxy_map)
            if not ver_id:
                self.send_json(404, {"error": "No matching live prototype proxy for route"})
                return

            # Redirect /live/<id> -> /live/<id>/ so relative URLs and SPA hash stay neatly namespaced
            if from_live_prefix and route == f"/live/{ver_id}":
                loc = f"/live/{ver_id}/" + (f"?{query}" if query else "")
                body = b""
                self.send_response(302)
                self.send_header("Location", loc)
                self.send_header("Set-Cookie", f"__rb_live_ver={ver_id}; Path=/; SameSite=Lax")
                self.send_header("Content-Length", "0")
                self.end_headers()
                return

            upstream_host, upstream_port = proxy_map[ver_id]
            target_path = upstream_path + (f"?{query}" if query else "")

            content_len = int(self.headers.get("Content-Length", "0") or "0")
            req_body = self.rfile.read(content_len) if content_len > 0 else None

            # Review-only mock API bypass (never hits real backend when review role cookie is active)
            cookies = self._parse_cookies()
            rev_role = cookies.get("__rb_review_role", "")
            rev_mode = (cookies.get("__rb_review_mode", "mock") or "mock").lower()
            if rev_role and rev_role != "guest" and rev_mode != "live":
                api_prefix, mock_doc = load_version_mock_api(board_root, ver_id)
                if mock_doc is not None and upstream_path.startswith(api_prefix):
                    subpath = upstream_path[len(api_prefix):] or "/"
                    mock_res = match_mock_api_response(mock_doc, rev_role, subpath, method)
                    if mock_res is not None:
                        m_status, m_ctype, m_body = mock_res
                        self.send_response(m_status)
                        self.send_header("Content-Type", m_ctype)
                        self.send_header("Content-Length", str(len(m_body)))
                        self.send_header("Cache-Control", "no-store")
                        if from_live_prefix:
                            self.send_header("Set-Cookie", f"__rb_live_ver={ver_id}; Path=/; SameSite=Lax")
                        self.end_headers()
                        if method != "HEAD" and m_body:
                            self.wfile.write(m_body)
                        return

            fwd_headers = {}
            for k, v in self.headers.items():
                kl = k.lower()
                if kl in strip_req_headers:
                    continue
                fwd_headers[k] = v
            fwd_headers["Host"] = f"{upstream_host}:{upstream_port}"
            fwd_headers["Accept-Encoding"] = "identity"
            fwd_headers["Origin"] = f"http://{upstream_host}:{upstream_port}"
            if req_body is not None:
                fwd_headers["Content-Length"] = str(len(req_body))

            conn = None
            try:
                conn = http.client.HTTPConnection(upstream_host, upstream_port, timeout=120)
                conn.request(method, target_path, body=req_body, headers=fwd_headers)
                resp = conn.getresponse()
                resp_body = resp.read()
                self.send_response(resp.status, resp.reason)
                extra_cookie = from_live_prefix
                for k, v in resp.getheaders():
                    kl = k.lower()
                    if kl in strip_resp_headers:
                        continue
                    if kl == "location" and v.startswith(f"http://{upstream_host}:{upstream_port}"):
                        v = v[len(f"http://{upstream_host}:{upstream_port}"):] or "/"
                    self.send_header(k, v)
                self.send_header("Content-Length", str(len(resp_body)))
                if extra_cookie:
                    self.send_header("Set-Cookie", f"__rb_live_ver={ver_id}; Path=/; SameSite=Lax")
                self.end_headers()
                if method != "HEAD" and resp_body:
                    self.wfile.write(resp_body)
            except Exception as exc:
                detail = f"Live prototype upstream http://{upstream_host}:{upstream_port} unreachable: {exc}"
                if from_live_prefix or "text/html" in (self.headers.get("Accept") or ""):
                    html = (
                        "<!doctype html><html lang='zh-CN'><head><meta charset='utf-8'>"
                        "<style>body{margin:0;min-height:100vh;display:grid;place-items:center;"
                        "background:#0F1218;color:#E5E7EB;font:14px/1.6 system-ui,sans-serif}"
                        "main{max-width:520px;padding:28px;border:1px solid #263041;border-radius:12px;"
                        "background:#161B22}h1{font-size:17px;margin:0 0 8px}code{color:#FCD34D}"
                        "p{margin:6px 0;color:#9CA3AF}</style></head><body><main>"
                        f"<h1>实时原型代理未连通（版本 {ver_id}）</h1>"
                        f"<p>无法连接本机开发服务 <code>http://{upstream_host}:{upstream_port}</code>。请确认前端开发服务已启动后刷新画板。</p>"
                        f"<p style='font-size:12px'>{detail}</p></main></body></html>"
                    ).encode("utf-8")
                    self.send_html(502, html)
                else:
                    self.send_json(502, {"error": detail, "version": ver_id})
            finally:
                if conn is not None:
                    try:
                        conn.close()
                    except Exception:
                        pass

        def do_HEAD(self):
            self._proxy_or_404("HEAD")

        def do_OPTIONS(self):
            self._proxy_or_404("OPTIONS")

        def do_PUT(self):
            self._proxy_or_404("PUT")

        def do_PATCH(self):
            self._proxy_or_404("PATCH")

        def do_DELETE(self):
            self._proxy_or_404("DELETE")

        def do_GET(self):
            parsed = urlparse(self.path)
            route = parsed.path

            if route in ("/", "/index.html"):
                if not ASSET_HTML.exists():
                    self.send_json(500, {"error": f"Template missing: {ASSET_HTML}"})
                    return
                self.send_html(200, ASSET_HTML.read_bytes())
                return

            if route == "/api/board":
                data = collect_board_state(board_root, inline_assets=False)
                cookies = self._parse_cookies()
                rev_role = cookies.get("__rb_review_role", "")
                rev_mode = (cookies.get("__rb_review_mode", "mock") or "mock").lower()
                if rev_role == "guest":
                    rev_role = ""
                data["reviewSession"] = {"role": rev_role, "mode": rev_mode}
                self.send_json(200, data)
                return

            if route.startswith("/files/"):
                rel = unquote(route[len("/files/"):]).lstrip("/")
                target = (board_root / rel).resolve()
                if not target.is_relative_to(board_root) or not target.is_file():
                    self.send_json(404, {"error": "File not found"})
                    return
                mime = mimetypes.guess_type(str(target))[0] or "application/octet-stream"
                body = target.read_bytes()
                self.send_response(200)
                self.send_header("Content-Type", mime)
                self.send_header("Content-Length", str(len(body)))
                self.send_header("Cache-Control", "no-cache")
                self.end_headers()
                self.wfile.write(body)
                return

            self._proxy_or_404("GET")

        def do_POST(self):
            parsed = urlparse(self.path)
            if parsed.path not in ("/api/feedback", "/api/delete-version", "/api/reset-board", "/api/review-session"):
                self._proxy_or_404("POST")
                return

            try:
                length = int(self.headers.get("Content-Length", "0"))
                raw = self.rfile.read(length).decode("utf-8") if length > 0 else "{}"
                payload = json.loads(raw) if raw.strip() else {}
            except Exception as exc:
                self.send_json(400, {"error": f"Invalid JSON: {exc}"})
                return

            if parsed.path == "/api/review-session":
                role = str(payload.get("role", "")).strip()
                mode = str(payload.get("mode", "mock")).strip().lower()
                if role and not re.match(r"^[a-zA-Z0-9._-]+$", role):
                    self.send_json(400, {"error": f"Invalid review role: {role}"})
                    return
                if mode not in ("mock", "live"):
                    mode = "mock"
                if not role or role == "guest":
                    role_val = ""
                    role_cookie = "__rb_review_role=; Path=/; Max-Age=0; SameSite=Lax"
                else:
                    role_val = role
                    role_cookie = f"__rb_review_role={role}; Path=/; SameSite=Lax"
                mode_cookie = f"__rb_review_mode={mode}; Path=/; SameSite=Lax"
                self.send_json(
                    200,
                    {"status": "ok", "role": role_val, "mode": mode},
                    extra_headers=[("Set-Cookie", role_cookie), ("Set-Cookie", mode_cookie)],
                )
                return

            if parsed.path == "/api/delete-version":
                ver_id = str(payload.get("version", "")).strip()
                if not delete_version_dir(board_root, ver_id):
                    self.send_json(404, {"error": f"Version not found or invalid: {ver_id}"})
                    return
                self.send_json(200, {"status": "deleted", "version": ver_id})
                return

            if parsed.path == "/api/reset-board":
                keep_v0 = bool(payload.get("keepBaseline", False))
                res = reset_board_dir(board_root, keep_v0=keep_v0, purge_root=False)
                self.send_json(200, {"status": "reset", "keepBaseline": keep_v0, **res})
                return

            ver_id = str(payload.get("version", "")).strip()
            items = payload.get("items", [])
            if not re.match(r"^[a-zA-Z0-9._-]+$", ver_id) or not isinstance(items, list):
                self.send_json(400, {"error": "Invalid version or items"})
                return

            vdir = (board_root / "versions" / ver_id).resolve()
            if not vdir.is_relative_to(board_root) or not vdir.is_dir():
                self.send_json(404, {"error": f"Version directory not found: {ver_id}"})
                return

            out_doc = {
                "version": ver_id,
                "updatedAt": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
                "items": items,
            }
            tmp_path = vdir / "user-feedback.json.tmp"
            final_path = vdir / "user-feedback.json"
            tmp_path.write_text(json.dumps(out_doc, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            os.replace(tmp_path, final_path)

            self.send_json(
                200,
                {
                    "status": "saved",
                    "version": ver_id,
                    "count": len(items),
                    "path": str(final_path.relative_to(board_root)),
                },
            )

    return ReviewBoardHandler


def main():
    parser = argparse.ArgumentParser(description="Local Visual Review Canvas Server (frontend-redesign-architect)")
    parser.add_argument("--dir", default=".redesign-board", help="Path to .redesign-board directory")
    parser.add_argument("--port", type=int, default=4872, help="Local port to bind on 127.0.0.1")
    parser.add_argument("--init", action="store_true", help="Initialize starter .redesign-board/ structure & .gitignore")
    parser.add_argument("--export-static", default="", help="Export standalone single-file HTML snapshot and exit")
    parser.add_argument("--reset", action="store_true", help="Clear generated versions/prototypes/specs inside .redesign-board/ to redo cleanly")
    parser.add_argument("--keep-v0", action="store_true", help="Used with --reset to keep v0 baseline and board-config.json")
    parser.add_argument("--purge", action="store_true", help="Delete the entire .redesign-board/ directory completely")
    args = parser.parse_args()

    board_dir = Path(args.dir)
    if args.purge:
        res = reset_board_dir(board_dir, purge_root=True)
        print(f"[OK] Purged review board directory: {board_dir} ({res})")
        return

    if args.reset:
        res = reset_board_dir(board_dir, keep_v0=args.keep_v0, purge_root=False)
        print(f"[OK] Reset review board: removed={res['removed']}, kept={res['kept']}")
        return

    if args.init:
        init_board_dir(board_dir)
        if not args.export_static:
            return

    if not board_dir.exists():
        print(f"[ERROR] Board directory not found: {board_dir}. Run with --init first.", file=sys.stderr)
        sys.exit(1)

    if args.export_static:
        export_static_html(board_dir, Path(args.export_static))
        return

    server = ThreadingHTTPServer(("127.0.0.1", args.port), make_handler(board_dir))
    url = f"http://127.0.0.1:{server.server_port}"
    print(f"Visual Review Canvas running at: {url}")
    print(f"Serving board directory: {board_dir.resolve()}")
    proxies = get_proxy_map(board_dir)
    for ver_id, (phost, pport) in proxies.items():
        print(f"[proxy] {ver_id} -> http://{phost}:{pport}/ (same-origin /live/{ver_id}/)")
    print("Press Ctrl+C to stop.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
