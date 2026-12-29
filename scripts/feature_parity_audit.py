#!/usr/bin/env python3
"""
Feature Parity Audit Gate (Fail-Closed) for frontend-redesign-architect.

Verifies that prototypes (especially Mode B clean-slate rebuilds) preserve 100%
of real business content, required screen features, control depth, and business
model truth, preventing "subtracting features just to pass layout_validator".

Usage:
  python3 scripts/feature_parity_audit.py --init-template .redesign-board/headless-manifest.json
  python3 scripts/feature_parity_audit.py .redesign-board/headless-manifest.json .redesign-board/preview-demo.html
  python3 scripts/feature_parity_audit.py .redesign-board/headless-manifest.json .redesign-board/preview-demo.html --playwright
"""
import argparse
import json
import os
import re
import sys
from pathlib import Path

TEMPLATE = {
    "project": "Project Name",
    "source_files": [
        "src/api/client.ts",
        "src/api/dto.ts"
    ],
    "business_model_facts": [
        "Describe core business model truth here (e.g. how billing, roles, and permissions work)."
    ],
    "forbidden_terms": [
        "EXAMPLE_WRONG_TERM"
    ],
    "global_required_terms": [
        "PROJECT_BRAND_NAME"
    ],
    "screens": [
        {
            "id": "home",
            "name": "首页名称",
            "role": "creator",
            "required_terms": [
                "核心功能词1",
                {"any_of": ["同义功能A", "同义功能B"], "label": "核心功能2"}
            ],
            "forbidden_terms": [],
            "min_controls": 5
        }
    ]
}


def load_manifest(path: Path):
    if not path.exists():
        return None, f"Manifest not found: {path}"
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        return None, f"Invalid manifest JSON: {exc}"
    if not isinstance(data, dict):
        return None, "Manifest root must be a JSON object"
    screens = data.get("screens")
    if not isinstance(screens, list) or not screens:
        return None, "Manifest must contain a non-empty 'screens' array"
    return data, None


def collect_local_texts(target: Path):
    """Collect text from target HTML (plus linked local classic <script src>)
    or from all HTML/JS/CSS/JSON files if target is a directory."""
    chunks = []
    visited = set()

    def read_file(p: Path):
        rp = str(p.resolve())
        if rp in visited or not p.is_file():
            return
        visited.add(rp)
        try:
            txt = p.read_text(encoding="utf-8", errors="ignore")
        except Exception:
            return
        chunks.append((p, txt))
        if p.suffix.lower() in (".html", ".htm"):
            for m in re.finditer(r'<script\b[^>]*\bsrc=["\']([^"\']+)["\']', txt, flags=re.I):
                src = m.group(1).strip()
                if not src or src.startswith(("http://", "https://", "//", "data:")):
                    continue
                cand = (p.parent / src.split("?")[0].split("#")[0]).resolve()
                if cand.is_file():
                    read_file(cand)

    if target.is_dir():
        for root, dirs, files in os.walk(target):
            dirs[:] = [d for d in dirs if d not in {"node_modules", ".git", "dist", "build", "__pycache__"}]
            for fn in files:
                fp = Path(root) / fn
                if fp.suffix.lower() in {".html", ".htm", ".js", ".mjs", ".css", ".json"}:
                    read_file(fp)
    else:
        read_file(target)
    return chunks


def norm(text: str) -> str:
    return re.sub(r"\s+", " ", text or "")


def term_present(haystack: str, spec) -> tuple[bool, str]:
    h = norm(haystack).lower()
    if isinstance(spec, str):
        needle = spec.strip()
        return (needle.lower() in h), needle
    if isinstance(spec, dict):
        label = str(spec.get("label") or " / ".join(spec.get("any_of") or []))
        opts = spec.get("any_of")
        if isinstance(opts, list) and opts:
            return any(str(o).strip().lower() in h for o in opts if str(o).strip()), label
        if spec.get("all_of") and isinstance(spec["all_of"], list):
            ok = all(str(o).strip().lower() in h for o in spec["all_of"] if str(o).strip())
            return ok, label
        if spec.get("regex"):
            return bool(re.search(str(spec["regex"]), haystack)), label
    return False, str(spec)


def find_term_context(combined: str, term: str, window: int = 28) -> str:
    idx = combined.lower().find(term.lower())
    if idx < 0:
        return ""
    start = max(0, idx - window)
    end = min(len(combined), idx + len(term) + window)
    return norm(combined[start:end])


def static_audit(manifest: dict, target: Path):
    issues = []
    source_files = manifest.get("source_files") or []
    if not source_files:
        issues.append({
            "severity": "WARNING",
            "rule": "FP-06",
            "detail": "source_files is empty; Gate 1 headless extraction was not traced to real source files."
        })

    chunks = collect_local_texts(target)
    if not chunks:
        issues.append({
            "severity": "ERROR",
            "rule": "FP-01",
            "detail": f"No readable HTML/JS/CSS files found at {target}"
        })
        return issues

    combined = "\n".join(txt for _, txt in chunks)

    # Global required terms
    for spec in (manifest.get("global_required_terms") or []):
        ok, label = term_present(combined, spec)
        if not ok:
            issues.append({
                "severity": "ERROR",
                "rule": "FP-03",
                "scope": "global",
                "detail": f"Missing global required business term: {label}"
            })

    # Global forbidden terms
    for term in (manifest.get("forbidden_terms") or []):
        t = str(term).strip()
        if not t:
            continue
        if t.lower() in combined.lower():
            ctx = find_term_context(combined, t)
            issues.append({
                "severity": "ERROR",
                "rule": "FP-04",
                "scope": "global",
                "detail": f"Forbidden term '{t}' found in prototype (context: \"{ctx}\")"
            })

    # Screen presence & per-screen required/forbidden terms
    for sc in manifest.get("screens", []):
        sid = str(sc.get("id", "")).strip()
        if not sid:
            continue
        id_present = bool(re.search(r'\b' + re.escape(sid) + r'\b', combined))
        data_present = bool(re.search(r'data-screen\s*=\s*["\']' + re.escape(sid) + r'["\']', combined))
        if not (id_present or data_present):
            issues.append({
                "severity": "ERROR",
                "rule": "FP-02",
                "screen": sid,
                "detail": f"Declared screen id '{sid}' ({sc.get('name', '')}) not found in prototype."
            })
        for spec in (sc.get("required_terms") or []):
            ok, label = term_present(combined, spec)
            if not ok:
                issues.append({
                    "severity": "ERROR",
                    "rule": "FP-03",
                    "screen": sid,
                    "detail": f"Screen '{sid}' missing required feature term: {label}"
                })
        for term in (sc.get("forbidden_terms") or []):
            t = str(term).strip()
            if not t:
                continue
            if t.lower() in combined.lower():
                ctx = find_term_context(combined, t)
                issues.append({
                    "severity": "ERROR",
                    "rule": "FP-04",
                    "screen": sid,
                    "detail": f"Screen '{sid}' contains forbidden term '{t}' (context: \"{ctx}\")"
                })
    return issues


def playwright_audit(manifest: dict, target: Path):
    issues = []
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        issues.append({
            "severity": "ERROR",
            "rule": "FP-05",
            "detail": "Playwright is not installed; cannot run --playwright feature parity audit."
        })
        return issues

    raw = os.path.abspath(str(target))
    base_url = raw if raw.startswith(("http://", "https://", "file://")) else Path(raw).as_uri()
    sep = "&" if "?" in base_url else "?"

    control_sel = "button, a[href], input:not([type='hidden']), select, textarea, [role='button'], [role='tab']"
    measure_js = """
    (sel) => {
      const controls = Array.from(document.querySelectorAll(sel)).filter(el => {
        const s = getComputedStyle(el);
        if (s.display === 'none' || s.visibility === 'hidden' || parseFloat(s.opacity) === 0) return false;
        const r = el.getBoundingClientRect();
        return r.width > 1 && r.height > 1;
      });
      return {
        screen: document.documentElement.dataset.screen || document.body.dataset.screen || '',
        text: (document.body && document.body.innerText) || '',
        controls: controls.length
      };
    }
    """

    screens = manifest.get("screens") or []
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        ctx = browser.new_context(viewport={"width": 1440, "height": 900})
        page = ctx.new_page()
        for sc in screens:
            sid = str(sc.get("id", "")).strip()
            if not sid:
                continue
            page_errors = []
            page.on("pageerror", lambda err: page_errors.append(str(err)))
            url = f"{base_url}{sep}screen={sid}"
            page.goto(url, wait_until="networkidle", timeout=30000)
            page.wait_for_timeout(300)
            info = page.evaluate(measure_js, control_sel)
            for err in page_errors:
                issues.append({
                    "severity": "ERROR",
                    "rule": "FP-05",
                    "screen": sid,
                    "detail": f"Runtime pageerror on screen '{sid}': {err[:200]}"
                })
            observed_screen = str(info.get("screen") or "").strip()
            if observed_screen and observed_screen != sid:
                issues.append({
                    "severity": "ERROR",
                    "rule": "FP-05",
                    "screen": sid,
                    "detail": f"dataset.screen mismatch: expected '{sid}', got '{observed_screen}'"
                })
            body_text = str(info.get("text") or "")
            for spec in (sc.get("required_terms") or []):
                ok, label = term_present(body_text, spec)
                if not ok:
                    issues.append({
                        "severity": "ERROR",
                        "rule": "FP-03",
                        "screen": sid,
                        "detail": f"Rendered screen '{sid}' (Playwright) missing visible required term: {label}"
                    })
            for term in (sc.get("forbidden_terms") or []):
                t = str(term).strip()
                if t and t.lower() in body_text.lower():
                    issues.append({
                        "severity": "ERROR",
                        "rule": "FP-04",
                        "screen": sid,
                        "detail": f"Rendered screen '{sid}' (Playwright) shows forbidden term '{t}'"
                    })
            min_ctrl = sc.get("min_controls", 3)
            ctrl_count = int(info.get("controls") or 0)
            if ctrl_count < int(min_ctrl):
                issues.append({
                    "severity": "ERROR",
                    "rule": "FP-05",
                    "screen": sid,
                    "detail": f"Rendered screen '{sid}' has only {ctrl_count} visible interactive controls (minimum {min_ctrl}); shell may be over-simplified."
                })
        ctx.close()
        browser.close()
    return issues


def main():
    parser = argparse.ArgumentParser(description="Fail-Closed Feature Parity Audit (frontend-redesign-architect)")
    parser.add_argument("manifest", nargs="?", help="Path to headless-manifest.json")
    parser.add_argument("target", nargs="?", help="Target prototype HTML file or URL or directory")
    parser.add_argument("--playwright", action="store_true", help="Also render each ?screen=<id> in Chromium")
    parser.add_argument("--init-template", metavar="OUT_PATH", help="Write starter headless-manifest.json template and exit")
    args = parser.parse_args()

    if args.init_template:
        out_path = Path(args.init_template)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(json.dumps(TEMPLATE, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(json.dumps({"status": "TEMPLATE_WRITTEN", "path": str(out_path)}, ensure_ascii=False))
        return 0

    if not args.manifest or not args.target:
        parser.error("Both manifest and target are required unless --init-template is used.")

    manifest_path = Path(args.manifest)
    manifest, err = load_manifest(manifest_path)
    if err:
        report = {
            "status": "FAIL",
            "errors": 1,
            "warnings": 0,
            "screens_checked": 0,
            "issues": [{"severity": "ERROR", "rule": "FP-01", "detail": err}]
        }
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return 1

    raw_target = args.target
    target = Path(raw_target) if not raw_target.startswith(("http://", "https://", "file://")) else None
    if target is not None and not target.exists():
        report = {
            "status": "FAIL",
            "errors": 1,
            "warnings": 0,
            "screens_checked": 0,
            "issues": [{"severity": "ERROR", "rule": "FP-01", "detail": f"Target not found: {target}"}]
        }
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return 1

    issues = static_audit(manifest, target if target is not None else manifest_path)
    if args.playwright:
        if target is None:
            issues.append({
                "severity": "ERROR",
                "rule": "FP-05",
                "detail": "--playwright requires a local HTML file path or URL target."
            })
        else:
            issues.extend(playwright_audit(manifest, target))

    errors = sum(1 for x in issues if x["severity"] == "ERROR")
    warnings = sum(1 for x in issues if x["severity"] == "WARNING")
    status = "FAIL" if errors > 0 else ("WARN" if warnings > 0 else "PASS")
    report = {
        "project": manifest.get("project", ""),
        "status": status,
        "errors": errors,
        "warnings": warnings,
        "screens_checked": len(manifest.get("screens") or []),
        "issues": issues
    }
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 1 if errors > 0 else 0


if __name__ == "__main__":
    sys.exit(main())
