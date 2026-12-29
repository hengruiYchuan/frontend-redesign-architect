#!/usr/bin/env python3
"""
Playwright Real-Render Geometric Layout Validator for frontend-redesign-architect.
Runs 8 real-DOM pixel-level checks on a local HTML file or URL before Gate 2 review.

Usage:
  python3 scripts/layout_validator.py path/to/demo.html
  python3 scripts/layout_validator.py http://localhost:5173 --mobile
"""
import argparse
import json
import os
import sys
from pathlib import Path


VALIDATOR_JS = r"""
() => {
  const issues = [];
  const vw = window.innerWidth;
  const vh = window.innerHeight;

  // R1: Horizontal Overflow
  const docSw = document.documentElement.scrollWidth;
  if (docSw > vw + 2) {
    issues.push({
      rule: "R1_HORIZONTAL_OVERFLOW",
      severity: "ERROR",
      detail: `scrollWidth (${docSw}px) exceeds viewport (${vw}px) by ${docSw - vw}px`,
      fix: "Add min-w-0 on flex/grid children, check fixed-width elements, or apply overflow-x-hidden safely."
    });
  }

  const isVisible = (el) => {
    const s = getComputedStyle(el);
    if (s.display === "none" || s.visibility === "hidden" || parseFloat(s.opacity) === 0) return false;
    const r = el.getBoundingClientRect();
    return r.width > 0.5 && r.height > 0.5;
  };

  // R2: Clipped Text / Overflow inside Cards & Controls
  const clipTargets = document.querySelectorAll("article, section, .card, button, a, h1, h2, h3, p, td, th");
  let clipCount = 0;
  for (const el of clipTargets) {
    if (!isVisible(el)) continue;
    const s = getComputedStyle(el);
    if (s.overflowX === "hidden" && el.scrollWidth > el.clientWidth + 6 && el.textContent.trim().length > 0) {
      if (clipCount < 5) {
        issues.push({
          rule: "R2_CARD_TEXT_CLIP",
          severity: "WARNING",
          detail: `<${el.tagName.toLowerCase()}> "${el.textContent.trim().slice(0, 28)}" clipped horizontally (+${el.scrollWidth - el.clientWidth}px)`,
          fix: "Increase container width, allow wrapping, or tighten label copy."
        });
      }
      clipCount++;
    }
  }

  // R3: Interactive Sibling Collision
  const buttons = Array.from(document.querySelectorAll("button, a[href], [role='button']")).filter(isVisible);
  let colCount = 0;
  for (let i = 0; i < buttons.length; i++) {
    const r1 = buttons[i].getBoundingClientRect();
    if (r1.top > vh * 1.5) continue;
    for (let j = i + 1; j < buttons.length; j++) {
      if (buttons[i].contains(buttons[j]) || buttons[j].contains(buttons[i])) continue;
      const r2 = buttons[j].getBoundingClientRect();
      const ox = Math.min(r1.right, r2.right) - Math.max(r1.left, r2.left);
      const oy = Math.min(r1.bottom, r2.bottom) - Math.max(r1.top, r2.top);
      if (ox > 4 && oy > 4) {
        if (colCount < 4) {
          issues.push({
            rule: "R3_ELEMENT_COLLISION",
            severity: "ERROR",
            detail: `Interactive overlap (${Math.round(ox)}x${Math.round(oy)}px) between "${buttons[i].textContent.trim().slice(0,16)}" and "${buttons[j].textContent.trim().slice(0,16)}"`,
            fix: "Increase flex/grid gap or allow flex-wrap on toolbar/controls."
          });
        }
        colCount++;
      }
    }
  }

  // R4: Minimum Readable Font Size
  const minFont = vw < 600 ? 11 : 10;
  let smallFontCount = 0;
  for (const el of document.querySelectorAll("p, span, li, td, label, button, a")) {
    if (!isVisible(el) || !el.textContent.trim()) continue;
    const fs = parseFloat(getComputedStyle(el).fontSize);
    if (fs > 0 && fs < minFont) {
      if (smallFontCount < 4) {
        issues.push({
          rule: "R4_MIN_READABLE_FONT",
          severity: "WARNING",
          detail: `Tiny font ${fs.toFixed(1)}px on "${el.textContent.trim().slice(0, 24)}" (floor: ${minFont}px)`,
          fix: `Raise font-size to at least ${minFont}px (12px+ for body copy).`
        });
      }
      smallFontCount++;
    }
  }

  // R6: First-Screen 4-Band Visual Density Check
  const bands = [0, 0, 0, 0];
  const bandH = vh / 4;
  for (const el of document.querySelectorAll("h1, h2, h3, p, svg, canvas, img, article, .card, button")) {
    if (!isVisible(el)) continue;
    const r = el.getBoundingClientRect();
    if (r.bottom < 0 || r.top > vh) continue;
    const bIdx = Math.max(0, Math.min(3, Math.floor((Math.max(0, r.top) + Math.min(vh, r.bottom)) / 2 / bandH)));
    bands[bIdx]++;
  }
  const emptyBands = bands.map((c, i) => c === 0 ? i + 1 : null).filter(Boolean);
  if (emptyBands.length >= 2) {
    issues.push({
      rule: "R6_VIEWPORT_BAND_BALANCE",
      severity: "WARNING",
      detail: `First-screen bands ${emptyBands.join(", ")} have zero visible elements (counts: [${bands.join(", ")}])`,
      fix: "Rebalance above-the-fold vertical hierarchy so the viewport feels intentional rather than dead."
    });
  }

  // R7: Broken Images & Collapsed SVG/Canvas
  for (const img of document.querySelectorAll("img")) {
    if (isVisible(img) && img.naturalWidth === 0) {
      issues.push({
        rule: "R7_ZERO_SIZE_MEDIA",
        severity: "ERROR",
        detail: `Broken <img> src="${img.getAttribute("src") || ""}"`,
        fix: "Replace with valid base64 asset, verified URL, or inline SVG."
      });
    }
  }
  for (const media of document.querySelectorAll("svg, canvas")) {
    const s = getComputedStyle(media);
    if (s.display === "none") continue;
    const r = media.getBoundingClientRect();
    if (r.width === 0 || r.height === 0) {
      issues.push({
        rule: "R7_ZERO_SIZE_MEDIA",
        severity: "WARNING",
        detail: `Collapsed <${media.tagName.toLowerCase()}> (${r.width}x${r.height})`,
        fix: "Give SVG/Canvas explicit container height or viewBox."
      });
    }
  }

  return { viewport: `${vw}x${vh}`, bands, issues };
}
"""


def run_check(target: str, check_mobile: bool = False):
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print(json.dumps({
            "status": "SKIPPED",
            "reason": "playwright not installed; run `pip install playwright && playwright install chromium`"
        }, ensure_ascii=False, indent=2))
        return 0

    url = target
    if not target.startswith(("http://", "https://", "file://")):
        url = Path(os.path.abspath(target)).as_uri()

    viewports = [(1440, 900)]
    if check_mobile:
        viewports.append((390, 844))

    report = {"target": target, "runs": [], "errors": 0, "warnings": 0}
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        for vw, vh in viewports:
            page = browser.new_page(viewport={"width": vw, "height": vh})
            console_errors = []
            page.on("pageerror", lambda err: console_errors.append(str(err)))
            page.on("console", lambda msg: console_errors.append(msg.text) if msg.type == "error" else None)

            page.goto(url, wait_until="networkidle", timeout=30000)
            page.wait_for_timeout(400)
            res = page.evaluate(VALIDATOR_JS)
            for ce in console_errors:
                res["issues"].append({
                    "rule": "R8_CONSOLE_AND_PAGE_ERRORS",
                    "severity": "ERROR",
                    "detail": ce[:200],
                    "fix": "Resolve runtime JS exception before delivering Demo."
                })
            report["runs"].append(res)
            for iss in res["issues"]:
                if iss["severity"] == "ERROR":
                    report["errors"] += 1
                else:
                    report["warnings"] += 1
            page.close()
        browser.close()

    report["status"] = "FAIL" if report["errors"] > 0 else ("WARN" if report["warnings"] > 0 else "PASS")
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 1 if report["errors"] > 0 else 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Playwright Real-Render Layout Validator")
    parser.add_argument("target", help="Local HTML file path or http(s) URL")
    parser.add_argument("--mobile", action="store_true", help="Also validate 390x844 mobile viewport")
    args = parser.parse_args()
    sys.exit(run_check(args.target, check_mobile=args.mobile))
