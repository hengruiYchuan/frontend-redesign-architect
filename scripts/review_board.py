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

    class ReviewBoardHandler(BaseHTTPRequestHandler):
        def log_message(self, fmt, *args):
            sys.stderr.write(f"[review-board] {self.address_string()} - {fmt % args}\n")

        def send_json(self, code: int, obj):
            body = json.dumps(obj, ensure_ascii=False).encode("utf-8")
            self.send_response(code)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(body)

        def do_GET(self):
            parsed = urlparse(self.path)
            route = parsed.path

            if route in ("/", "/index.html"):
                if not ASSET_HTML.exists():
                    self.send_json(500, {"error": f"Template missing: {ASSET_HTML}"})
                    return
                body = ASSET_HTML.read_bytes()
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Length", str(len(body)))
                self.send_header("Cache-Control", "no-store")
                self.end_headers()
                self.wfile.write(body)
                return

            if route == "/api/board":
                data = collect_board_state(board_root, inline_assets=False)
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

            self.send_json(404, {"error": "Not found"})

        def do_POST(self):
            parsed = urlparse(self.path)
            if parsed.path not in ("/api/feedback", "/api/delete-version", "/api/reset-board"):
                self.send_json(404, {"error": "Not found"})
                return

            try:
                length = int(self.headers.get("Content-Length", "0"))
                raw = self.rfile.read(length).decode("utf-8") if length > 0 else "{}"
                payload = json.loads(raw) if raw.strip() else {}
            except Exception as exc:
                self.send_json(400, {"error": f"Invalid JSON: {exc}"})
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
    print("Press Ctrl+C to stop.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
