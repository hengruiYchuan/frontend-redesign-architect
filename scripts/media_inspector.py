#!/usr/bin/env python3
"""
Real-Asset Pre-Flight Inspector & Material-Derived Palette / Safe-Overlay Analyzer (v9).
Zero-dependency baseline (stdlib PNG/JPEG/GIF/WebP/SVG dimension & font parser),
automatically enhanced when Pillow (PIL) is installed to extract perceptual color swatches,
WCAG sRGB contrast pairs, and 9-zone low-variance safe text-overlay quadrants + scrim CSS.

Usage:
  python3 scripts/media_inspector.py path/to/assets_dir
  python3 scripts/media_inspector.py path/to/hero.jpg --out .redesign-board/media-manifest.json
"""
import argparse
import json
import math
import os
import re
import struct
import sys
from pathlib import Path

IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".webp", ".gif", ".svg"}
FONT_EXTS = {".woff2", ".woff", ".ttf", ".otf"}


def parse_png_size(data: bytes):
    if len(data) >= 24 and data[:8] == b"\x89PNG\r\n\x1a\n":
        w, h = struct.unpack(">II", data[16:24])
        return int(w), int(h)
    return None, None


def parse_gif_size(data: bytes):
    if len(data) >= 10 and data[:6] in (b"GIF87a", b"GIF89a"):
        w, h = struct.unpack("<HH", data[6:10])
        return int(w), int(h)
    return None, None


def parse_jpeg_size(data: bytes):
    if len(data) < 4 or data[0:2] != b"\xff\xd8":
        return None, None
    i = 2
    n = len(data)
    while i < n:
        if data[i] != 0xFF:
            i += 1
            continue
        while i < n and data[i] == 0xFF:
            i += 1
        if i >= n:
            break
        marker = data[i]
        i += 1
        if marker in (0xD8, 0xD9, 0x01) or (0xD0 <= marker <= 0xD7):
            continue
        if i + 2 > n:
            break
        seg_len = struct.unpack(">H", data[i : i + 2])[0]
        if marker in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
            if i + 7 <= n:
                h, w = struct.unpack(">HH", data[i + 3 : i + 7])
                return int(w), int(h)
            break
        i += seg_len
    return None, None


def parse_webp_size(data: bytes):
    if len(data) < 30 or data[0:4] != b"RIFF" or data[8:12] != b"WEBP":
        return None, None
    chunk = data[12:16]
    if chunk == b"VP8X" and len(data) >= 30:
        w = 1 + int.from_bytes(data[24:27], "little")
        h = 1 + int.from_bytes(data[27:30], "little")
        return w, h
    if chunk == b"VP8 " and len(data) >= 30 and data[23:26] == b"\x9d\x01\x2a":
        w, h = struct.unpack("<HH", data[26:30])
        return w & 0x3FFF, h & 0x3FFF
    if chunk == b"VP8L" and len(data) >= 25:
        bits = struct.unpack("<I", data[21:25])[0]
        w = (bits & 0x3FFF) + 1
        h = ((bits >> 14) & 0x3FFF) + 1
        return w, h
    return None, None


def parse_svg_size(path: Path):
    try:
        head = path.read_text(encoding="utf-8", errors="ignore")[:2048]
        vb = re.search(r'viewBox\s*=\s*["\']\s*[\d.-]+\s+[\d.-]+\s+([\d.]+)\s+([\d.]+)\s*["\']', head)
        if vb:
            return int(float(vb.group(1))), int(float(vb.group(2)))
        wm = re.search(r'\bwidth\s*=\s*["\']\s*([\d.]+)', head)
        hm = re.search(r'\bheight\s*=\s*["\']\s*([\d.]+)', head)
        if wm and hm:
            return int(float(wm.group(1))), int(float(hm.group(1)))
    except Exception:
        pass
    return None, None


def get_image_dimensions(path: Path):
    ext = path.suffix.lower()
    if ext == ".svg":
        return parse_svg_size(path)
    try:
        with path.open("rb") as f:
            head = f.read(65536)
        if ext == ".png":
            return parse_png_size(head)
        if ext in (".jpg", ".jpeg"):
            return parse_jpeg_size(head)
        if ext == ".gif":
            return parse_gif_size(head)
        if ext == ".webp":
            return parse_webp_size(head)
    except Exception:
        pass
    return None, None


def relative_luminance(rgb):
    def chan(v):
        c = v / 255.0
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = rgb
    return 0.2126 * chan(r) + 0.7152 * chan(g) + 0.0722 * chan(b)


def contrast_ratio(rgb1, rgb2):
    l1 = relative_luminance(rgb1)
    l2 = relative_luminance(rgb2)
    hi, lo = max(l1, l2), min(l1, l2)
    return round((hi + 0.05) / (lo + 0.05), 2)


def rgb_to_hex(rgb):
    return "#{:02x}{:02x}{:02x}".format(*rgb)


def analyze_with_pillow(path: Path):
    """Extract material-derived palette + 9-zone safe text overlay analysis when PIL is installed."""
    try:
        from PIL import Image
    except ImportError:
        return None
    if path.suffix.lower() == ".svg":
        return None

    try:
        with Image.open(path) as im:
            im_rgb = im.convert("RGB")
            w, h = im_rgb.size
            small = im_rgb.resize((120, max(1, int(120 * h / max(1, w)))), Image.Resampling.LANCZOS)
            pal = small.quantize(colors=6, method=Image.Quantize.MEDIANCUT)
            palette_raw = pal.getpalette()[:18]
            counts = sorted(pal.getcolors() or [], reverse=True)
            total_px = sum(c for c, _ in counts) or 1

            swatches = []
            for cnt, idx in counts[:5]:
                base = idx * 3
                if base + 2 >= len(palette_raw):
                    continue
                rgb = (palette_raw[base], palette_raw[base + 1], palette_raw[base + 2])
                ink_light = (250, 250, 250)
                ink_dark = (18, 19, 22)
                c_light = contrast_ratio(rgb, ink_light)
                c_dark = contrast_ratio(rgb, ink_dark)
                best_ink = "#FAFAFA" if c_light >= c_dark else "#121316"
                swatches.append({
                    "fill": rgb_to_hex(rgb),
                    "ink": best_ink,
                    "contrast": max(c_light, c_dark),
                    "coverage_pct": round(cnt * 100.0 / total_px, 1),
                })

            # 3x3 zone luminance + variance analysis for safe text placement
            sw, sh = small.size
            zones = []
            zone_names = [
                ("top-left", 0, 0, "to bottom right"),
                ("top-center", 1, 0, "to bottom"),
                ("top-right", 2, 0, "to bottom left"),
                ("mid-left", 0, 1, "to right"),
                ("center", 1, 1, "radial"),
                ("mid-right", 2, 1, "to left"),
                ("bottom-left", 0, 2, "to top right"),
                ("bottom-center", 1, 2, "to top"),
                ("bottom-right", 2, 2, "to top left"),
            ]
            for zname, gx, gy, grad_dir in zone_names:
                x0, x1 = int(gx * sw / 3), max(1, int((gx + 1) * sw / 3))
                y0, y1 = int(gy * sh / 3), max(1, int((gy + 1) * sh / 3))
                crop = small.crop((x0, y0, x1, y1))
                pxs = list(crop.getdata())
                if not pxs:
                    continue
                lums = [0.2126 * r + 0.7152 * g + 0.0722 * b for r, g, b in pxs]
                mean_lum = sum(lums) / len(lums)
                var_lum = sum((x - mean_lum) ** 2 for x in lums) / len(lums)
                std_lum = math.sqrt(var_lum)
                avg_rgb = (
                    int(sum(r for r, _, _ in pxs) / len(pxs)),
                    int(sum(g for _, g, _ in pxs) / len(pxs)),
                    int(sum(b for _, _, b in pxs) / len(pxs)),
                )
                c_w = contrast_ratio(avg_rgb, (255, 255, 255))
                c_b = contrast_ratio(avg_rgb, (16, 17, 20))
                text_ink = "#FFFFFF" if c_w >= c_b else "#101114"
                raw_contrast = max(c_w, c_b)
                # Lower std_lum (calmer texture) + higher contrast = safer text zone
                calm_score = round(raw_contrast * 10 - std_lum * 0.25, 1)
                zones.append({
                    "zone": zname,
                    "text_ink": text_ink,
                    "raw_contrast": raw_contrast,
                    "texture_std": round(std_lum, 1),
                    "calm_score": calm_score,
                    "needs_scrim": raw_contrast < 4.5 or std_lum > 38,
                    "recommended_scrim": (
                        f"linear-gradient({grad_dir}, rgba(10,11,14,0.78) 0%, rgba(10,11,14,0.28) 55%, transparent 100%)"
                        if text_ink == "#FFFFFF"
                        else f"linear-gradient({grad_dir}, rgba(250,250,248,0.82) 0%, rgba(250,250,248,0.32) 55%, transparent 100%)"
                    ),
                })

            # Prefer edge/corner zones over center for editorial text overlays
            edge_zones = [z for z in zones if z["zone"] != "center"]
            edge_zones.sort(key=lambda z: z["calm_score"], reverse=True)
            best_text_zone = edge_zones[0] if edge_zones else None

            return {
                "width": w,
                "height": h,
                "palette_swatches": swatches,
                "best_text_overlay": best_text_zone,
                "alternate_text_zones": edge_zones[1:3],
            }
    except Exception:
        return None


def classify_aspect(w, h):
    if not w or not h:
        return "unknown", None, "object-position: 50% 50%;"
    ratio = round(w / h, 2)
    if ratio >= 2.0:
        return "ultrawide", ratio, "object-position: 50% 50%;"
    if ratio >= 1.35:
        return "landscape", ratio, "object-position: 50% 45%;"
    if ratio >= 0.85:
        return "square", ratio, "object-position: 50% 40%;"
    return "portrait", ratio, "object-position: 50% 20%;"  # protect faces/subjects on portrait crops


def inspect_target(target: Path, max_files: int = 36):
    files = []
    if target.is_file():
        files = [target]
    elif target.is_dir():
        for root, dirs, fnames in os.walk(target):
            dirs[:] = [d for d in sorted(dirs) if d not in ("node_modules", ".git", "__pycache__", ".redesign-board")]
            for fn in sorted(fnames):
                p = Path(root) / fn
                if p.suffix.lower() in IMAGE_EXTS or p.suffix.lower() in FONT_EXTS:
                    files.append(p)
                    if len(files) >= max_files:
                        break
            if len(files) >= max_files:
                break

    images = []
    fonts = []
    warnings = []

    for p in files:
        ext = p.suffix.lower()
        size_kb = round(p.stat().st_size / 1024.0, 1)
        rel = str(p.relative_to(target)) if target.is_dir() else p.name
        if ext in FONT_EXTS:
            fonts.append({"file": rel, "format": ext.lstrip("."), "size_kb": size_kb})
            if size_kb > 2500:
                warnings.append(f"Large unsubsetted font '{rel}' ({size_kb} KB): subset or use unicode-range woff2.")
            continue

        w, h = get_image_dimensions(p)
        pil_info = analyze_with_pillow(p)
        if pil_info:
            w = w or pil_info["width"]
            h = h or pil_info["height"]

        orient, ratio, obj_pos = classify_aspect(w, h)
        entry = {
            "file": rel,
            "format": ext.lstrip("."),
            "size_kb": size_kb,
            "width": w,
            "height": h,
            "aspect_ratio": ratio,
            "orientation": orient,
            "suggested_object_position": obj_pos,
        }
        if pil_info:
            entry["palette_swatches"] = pil_info["palette_swatches"]
            entry["best_text_overlay"] = pil_info["best_text_overlay"]
            entry["alternate_text_zones"] = pil_info["alternate_text_zones"]
        if w and h and (w < 400 or h < 300) and ext != ".svg":
            warnings.append(f"Low-res raster '{rel}' ({w}x{h}): avoid full-bleed 1440px hero placement.")
        if size_kb > 3000:
            warnings.append(f"Heavy image '{rel}' ({size_kb} KB): compress to WebP/JPEG <= 500 KB for fast LCP.")
        images.append(entry)

    return {
        "target": str(target),
        "pillow_color_analysis": any("palette_swatches" in img for img in images),
        "summary": {
            "image_count": len(images),
            "font_count": len(fonts),
            "warning_count": len(warnings),
        },
        "warnings": warnings,
        "images": images,
        "fonts": fonts,
    }


def main():
    parser = argparse.ArgumentParser(description="Real-Asset Pre-Flight Inspector & Palette/Overlay Analyzer")
    parser.add_argument("target", help="Image file or assets directory to inspect")
    parser.add_argument("--out", default=None, help="Optional path to write JSON manifest (e.g. .redesign-board/media-manifest.json)")
    parser.add_argument("--max-files", type=int, default=36, help="Maximum files to inspect (default: 36)")
    args = parser.parse_args()

    target = Path(args.target)
    if not target.exists():
        print(json.dumps({"status": "ERROR", "reason": f"Path not found: {target}"}, ensure_ascii=False))
        return 2

    report = inspect_target(target, max_files=args.max_files)
    rendered = json.dumps(report, ensure_ascii=False, indent=2)
    if args.out:
        out_path = Path(args.out)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(rendered, encoding="utf-8")
    print(rendered)
    return 0


if __name__ == "__main__":
    sys.exit(main())
