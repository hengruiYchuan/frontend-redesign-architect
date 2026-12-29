#!/usr/bin/env python3
"""
Visual Asset Audit Gate (Zero-Dependency Python 3)
Scans HTML / SVG / CSS / TSX / JSX files for silent visual asset defects:
  1. Duplicate SVG id="..." across inline SVGs (causes broken masks/gradients/filters)
  2. Opaque white fills (#fff/#ffffff/white) used as fake cutouts inside small SVG icons
  3. Placeholder / broken image URLs (via.placeholder, placehold.co, empty src="")
  4. Missing alt text on <img> elements
  5. @keyframes / SVG animations without prefers-reduced-motion fallback
  6. Fake Chinese italic (font-style: italic on CJK text)
  7. Multiple WebGL contexts on the same page
  8. Missing CJK-safe font fallback when Chinese text is present
"""

import os
import re
import sys
from collections import Counter
from pathlib import Path

TEXT_EXTS = {".html", ".htm", ".svg", ".css", ".tsx", ".jsx", ".vue", ".svelte"}
PLACEHOLDER_PATTERNS = [
    r"via\.placeholder\.com",
    r"placehold\.co",
    r"dummyimage\.com",
    r"loremflickr\.com",
    r"src=[\"']\s*[\"']",
]


def collect_files(target: Path):
    if target.is_file():
        return [target]
    files = []
    for root, dirs, filenames in os.walk(target):
        dirs[:] = [d for d in dirs if d not in {"node_modules", ".git", "dist", "build", ".next"}]
        for fn in filenames:
            p = Path(root) / fn
            if p.suffix.lower() in TEXT_EXTS:
                files.append(p)
    return files


def audit_file(path: Path):
    fails = []
    warns = []
    try:
        content = path.read_text(encoding="utf-8", errors="ignore")
    except Exception as e:
        return [f"READ_ERROR: {e}"], []

    rel = str(path)

    # 1. Duplicate SVG internal IDs (gradients, masks, clipPaths, filters)
    svg_blocks = re.findall(r"<svg\b[^>]*>.*?</svg>", content, flags=re.S | re.I)
    if len(svg_blocks) >= 2:
        all_svg_ids = []
        for block in svg_blocks:
            ids = re.findall(
                r"<(?:linearGradient|radialGradient|mask|clipPath|filter|pattern)\b[^>]*\bid=[\"']([^\"']+)[\"']",
                block,
                flags=re.I,
            )
            all_svg_ids.extend(ids)
        dups = [k for k, v in Counter(all_svg_ids).items() if v > 1]
        if dups:
            fails.append(
                f"DUPLICATE_SVG_ID: Duplicate gradient/mask/clipPath/filter IDs across inline SVGs ({', '.join(dups[:6])}). Suffix each SVG's IDs uniquely."
            )

    # 2. Opaque white fake cutouts inside small icons (<= 32px viewBox)
    for idx, block in enumerate(svg_blocks, 1):
        vb = re.search(r"viewBox=[\"']\s*0\s+0\s+(\d+(?:\.\d+)?)\s+(\d+(?:\.\d+)?)\s*[\"']", block, flags=re.I)
        if vb:
            w, h = float(vb.group(1)), float(vb.group(2))
            if w <= 32 and h <= 32:
                if re.search(r"fill=[\"'](?:#fff|#ffffff|white)[\"']", block, flags=re.I):
                    # Allow white fills inside obvious colored badge/app-icon containers (has gradient or colored rect background)
                    has_bg_rect = bool(re.search(r"<rect\b[^>]*fill=[\"'](?!none|transparent)", block, flags=re.I))
                    if not has_bg_rect:
                        warns.append(
                            f"OPAQUE_WHITE_ICON_FILL: Small icon SVG #{idx} ({int(w)}x{int(h)}) uses hardcoded white fill without container rect; verify dark-mode cutout transparency."
                        )

    # 3. Placeholder / empty image URLs
    for pat in PLACEHOLDER_PATTERNS:
        if re.search(pat, content, flags=re.I):
            fails.append(f"PLACEHOLDER_IMAGE: Matched forbidden placeholder/empty image pattern `{pat}`.")

    # 4. <img> without alt attribute
    img_tags = re.findall(r"<img\b[^>]*>", content, flags=re.I)
    missing_alt = [t for t in img_tags if not re.search(r"\balt=", t, flags=re.I)]
    if missing_alt:
        warns.append(f"MISSING_IMG_ALT: {len(missing_alt)} <img> tag(s) missing alt attribute.")

    # 5. Animations without prefers-reduced-motion
    has_anim = bool(re.search(r"@keyframes\b|animation\s*:", content, flags=re.I))
    has_rm = bool(re.search(r"prefers-reduced-motion", content, flags=re.I))
    if has_anim and not has_rm and path.suffix.lower() in {".html", ".htm", ".css"}:
        fails.append("MISSING_REDUCED_MOTION: Found CSS @keyframes/animation without @media (prefers-reduced-motion: reduce) fallback.")

    # 6. Multiple WebGLRenderer / getContext('webgl') calls
    webgl_hits = len(re.findall(r"new\s+THREE\.WebGLRenderer|getContext\(\s*[\"']webgl2?[\"']\s*\)", content))
    if webgl_hits > 1:
        fails.append(f"MULTIPLE_WEBGL_CONTEXTS: Found {webgl_hits} WebGL context initializations (max 1 per page).")

    # 7. CJK font & fake italic checks
    has_cjk = bool(re.search(r"[\u4e00-\u9fff]", content))
    if has_cjk and path.suffix.lower() in {".html", ".htm"}:
        has_cjk_font = bool(
            re.search(
                r"Noto\s+Sans\s+SC|Noto\s+Serif\s+SC|PingFang|LXGW|Smiley\s+Sans|HarmonyOS|PuHuiTi|MiSans|OPPO\s+Sans|Source\s+Han",
                content,
                flags=re.I,
            )
        )
        if not has_cjk_font:
            warns.append("CJK_FONT_STACK: Chinese content detected without explicit commercial-safe CJK font stack (e.g., Noto Sans SC / Noto Serif SC / PingFang SC).")
        if re.search(r"font-style\s*:\s*italic", content, flags=re.I):
            warns.append("CJK_FAKE_ITALIC: `font-style: italic` detected in a Chinese document; ensure it is only applied to Latin text, never CJK.")

    # 8. Oversized inline raster check (> 1.5MB single base64 image)
    for m in re.finditer(r"data:image/(?:png|jpeg|jpg|webp);base64,([A-Za-z0-9+/=]+)", content):
        if len(m.group(1)) > 2_000_000:
            warns.append("HEAVY_INLINE_BASE64: Inline base64 image exceeds ~1.5MB; compress/resize for production.")

    return [f"[{rel}] {x}" for x in fails], [f"[{rel}] {x}" for x in warns]


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 asset_audit.py <file_or_dir>")
        sys.exit(2)

    target = Path(sys.argv[1])
    if not target.exists():
        print(f"ERROR: Target not found: {target}")
        sys.exit(2)

    files = collect_files(target)
    all_fails = []
    all_warns = []
    for f in files:
        fl, wn = audit_file(f)
        all_fails.extend(fl)
        all_warns.extend(wn)

    print(f"Visual Asset Audit scanned {len(files)} file(s): {len(all_fails)} FAIL, {len(all_warns)} WARN")
    for item in all_fails:
        print(f"  FAIL  {item}")
    for item in all_warns:
        print(f"  WARN  {item}")

    sys.exit(1 if all_fails else 0)


if __name__ == "__main__":
    main()
