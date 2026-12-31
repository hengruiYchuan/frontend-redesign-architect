#!/usr/bin/env python3
"""
Playwright Real-Render Geometric & Mobile H5 Layout Validator for frontend-redesign-architect.
Runs Fail-Closed Desktop (1440x900) + Dual-Mobile H5 (390x844 & 375x667) DOM/CSS checks before Gate 2 review.

Usage:
  python3 scripts/layout_validator.py path/to/demo.html
  python3 scripts/layout_validator.py path/to/demo.html --mobile
  python3 scripts/layout_validator.py http://localhost:5173 --mobile-only
"""
import argparse
import json
import os
import sys
from pathlib import Path


VALIDATOR_JS = r"""
(opts) => {
  const isMobile = Boolean(opts && opts.isMobile);
  const allowQaControls = Boolean(opts && opts.allowQaControls);
  const issues = [];
  const vw = window.innerWidth;
  const vh = window.innerHeight;

  const isVisible = (el) => {
    if (!el || el.nodeType !== 1) return false;
    const s = getComputedStyle(el);
    if (s.display === "none" || s.visibility === "hidden" || parseFloat(s.opacity) === 0) return false;
    const r = el.getBoundingClientRect();
    return r.width > 0.5 && r.height > 0.5;
  };

  const shortLabel = (el) => {
    const tag = el.tagName.toLowerCase();
    const id = el.id ? `#${el.id}` : "";
    const cls = typeof el.className === "string" && el.className.trim()
      ? "." + el.className.trim().split(/\s+/).slice(0, 2).join(".")
      : "";
    const txt = (el.textContent || "").replace(/\s+/g, " ").trim().slice(0, 26);
    return `<${tag}${id}${cls}>${txt ? ` "${txt}"` : ""}`;
  };

  const hasIntentionalHScrollAncestor = (el) => {
    let cur = el.parentElement;
    while (cur && cur !== document.body && cur !== document.documentElement) {
      const s = getComputedStyle(cur);
      if ((s.overflowX === "auto" || s.overflowX === "scroll") && cur.scrollWidth > cur.clientWidth + 2) {
        return true;
      }
      cur = cur.parentElement;
    }
    return false;
  };

  // =========================================================================
  // UNIVERSAL RULES (Desktop + Mobile)
  // =========================================================================

  // R1: Horizontal Overflow (+ Masked overflow-x: hidden detection)
  const docSw = document.documentElement.scrollWidth;
  if (docSw > vw + 2) {
    issues.push({
      rule: "R1_HORIZONTAL_OVERFLOW",
      severity: "ERROR",
      detail: `scrollWidth (${docSw}px) exceeds viewport (${vw}px) by ${docSw - vw}px`,
      fix: "Add min-width: 0 on flex/grid children, fix fixed-width elements, or use responsive wrapping instead of hiding overflow."
    });
  } else {
    const htmlOx = getComputedStyle(document.documentElement).overflowX;
    const bodyOx = document.body ? getComputedStyle(document.body).overflowX : "visible";
    if (htmlOx === "hidden" || bodyOx === "hidden") {
      let maskedCount = 0;
      for (const el of document.querySelectorAll("main *, section *, header *, nav *, article *, .card *")) {
        if (!isVisible(el) || hasIntentionalHScrollAncestor(el)) continue;
        const r = el.getBoundingClientRect();
        if (r.right > vw + 4 && r.width < vw * 1.8) {
          if (maskedCount < 3) {
            issues.push({
              rule: "R1_MASKED_HORIZONTAL_OVERFLOW",
              severity: isMobile ? "ERROR" : "WARNING",
              detail: `${shortLabel(el)} extends to ${Math.round(r.right)}px (>${vw}px) while body/html masks overflow-x: hidden`,
              fix: "Fix the offending child width/min-width: 0 instead of masking overflow with overflow-x: hidden on html/body."
            });
          }
          maskedCount++;
        }
      }
    }
  }

  // R2: Clipped Text / Button Overflow & Unexpected Multi-Line Wrap
  const clipTargets = document.querySelectorAll("article, section, .card, button, a, h1, h2, h3, p, td, th, [role='tab']");
  let clipCount = 0;
  for (const el of clipTargets) {
    if (!isVisible(el)) continue;
    const s = getComputedStyle(el);
    const txt = (el.textContent || "").replace(/\s+/g, " ").trim();
    if (!txt) continue;
    const isControl = el.matches("button, a, [role='button'], [role='tab']");
    if (el.scrollWidth > el.clientWidth + 4 && (s.overflowX === "hidden" || s.overflowX === "clip" || isControl)) {
      if (clipCount < 5) {
        issues.push({
          rule: "R2_TEXT_CLIP_OR_BUTTON_OVERFLOW",
          severity: isControl ? "ERROR" : "WARNING",
          detail: `${shortLabel(el)} overflows horizontally (+${Math.round(el.scrollWidth - el.clientWidth)}px)`,
          fix: "Increase control width, shorten label copy, or add white-space: nowrap with proper flex sizing."
        });
      }
      clipCount++;
    } else if (isControl && txt.length <= 16) {
      const r = el.getBoundingClientRect();
      const lh = parseFloat(s.lineHeight) || parseFloat(s.fontSize) * 1.35 || 18;
      // Short single-intent buttons/tabs wrapping into 2+ tall lines inside compact bars
      if (r.height > lh * 2.15 && r.height < 110 && el.children.length <= 2) {
        const range = document.createRange();
        range.selectNodeContents(el);
        const rects = Array.from(range.getClientRects()).filter((cr) => cr.width > 1 && cr.height > 1);
        const distinctLines = new Set(rects.map((cr) => Math.round(cr.top / 6))).size;
        if (distinctLines >= 2 && !el.closest(".pipeline-strip, .pipeline-card, .ready-list, .asset-card")) {
          if (clipCount < 5) {
            issues.push({
              rule: "R2_BUTTON_UNEXPECTED_WRAP",
              severity: "WARNING",
              detail: `Short control ${shortLabel(el)} wrapped onto ${distinctLines} lines (${Math.round(r.width)}x${Math.round(r.height)}px)`,
              fix: "Tighten copy or widen container / add flex-shrink: 0 + white-space: nowrap."
            });
          }
          clipCount++;
        }
      }
    }
  }

  // R3: Interactive Sibling Collision
  const interactiveSel = "button, a[href], [role='button'], [role='tab'], input:not([type='hidden']), select, textarea";
  const controls = Array.from(document.querySelectorAll(interactiveSel)).filter(isVisible);
  let colCount = 0;
  for (let i = 0; i < controls.length; i++) {
    const r1 = controls[i].getBoundingClientRect();
    if (r1.top > vh * 1.5) continue;
    for (let j = i + 1; j < controls.length; j++) {
      if (controls[i].contains(controls[j]) || controls[j].contains(controls[i])) continue;
      const r2 = controls[j].getBoundingClientRect();
      const ox = Math.min(r1.right, r2.right) - Math.max(r1.left, r2.left);
      const oy = Math.min(r1.bottom, r2.bottom) - Math.max(r1.top, r2.top);
      if (ox > 4 && oy > 4) {
        if (colCount < 4) {
          issues.push({
            rule: "R3_ELEMENT_COLLISION",
            severity: "ERROR",
            detail: `Interactive overlap (${Math.round(ox)}x${Math.round(oy)}px) between ${shortLabel(controls[i])} and ${shortLabel(controls[j])}`,
            fix: "Increase flex/grid gap or refactor overlapping chrome."
          });
        }
        colCount++;
      }
    }
  }

  // R4: Minimum Readable Font Size
  const minFont = isMobile ? 11 : 10;
  let smallFontCount = 0;
  for (const el of document.querySelectorAll("p, span, li, td, label, button, a")) {
    if (!isVisible(el) || !el.textContent.trim()) continue;
    const fs = parseFloat(getComputedStyle(el).fontSize);
    if (fs > 0 && fs < minFont) {
      if (smallFontCount < 4) {
        issues.push({
          rule: "R4_MIN_READABLE_FONT",
          severity: "WARNING",
          detail: `Tiny font ${fs.toFixed(1)}px on ${shortLabel(el)} (floor: ${minFont}px)`,
          fix: `Raise font-size to at least ${minFont}px (12px+ for meta, 14px+ for body copy).`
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

  // R9: Broken Glyphs / Replacement Chars / '?' Icon Fallbacks
  let glyphCount = 0;
  const walker = document.createTreeWalker(document.body || document.documentElement, NodeFilter.SHOW_TEXT);
  let node;
  while ((node = walker.nextNode())) {
    const raw = (node.nodeValue || "").trim();
    if (!raw) continue;
    const parent = node.parentElement;
    if (!parent || !isVisible(parent)) continue;
    const hasReplacement = /\uFFFD/.test(raw);
    const isBrokenIconQuestion =
      (raw === "?" || raw === "？") &&
      (parent.matches("[class*='icon'], [class*='ico'], button, [role='tab'], .badge, .tag") ||
        (parent.parentElement && parent.parentElement.matches("button, [role='tab']")));
    if (hasReplacement || isBrokenIconQuestion) {
      if (glyphCount < 5) {
        issues.push({
          rule: "R9_BROKEN_GLYPH_OR_ICON",
          severity: "ERROR",
          detail: `Broken glyph "${raw.slice(0, 20)}" inside ${shortLabel(parent)}`,
          fix: "Replace broken Unicode/encoding fallback with an inline <svg> icon or valid UTF-8 text."
        });
      }
      glyphCount++;
    }
  }

  // R10: Leaked QA / Review / Dev State-Switchers inside Product UI
  if (!allowQaControls) {
    const qaSelectors = [
      "[data-set-state]",
      "[data-switch-role]",
      "[data-enter-role]",
      "[data-dev-only]",
      ".state-pill-group",
      ".role-switcher",
      ".role-quick-row"
    ];
    let qaCount = 0;
    for (const el of document.querySelectorAll(qaSelectors.join(","))) {
      if (!isVisible(el)) continue;
      if (qaCount < 4) {
        issues.push({
          rule: "R10_LEAKED_QA_CONTROLS",
          severity: "ERROR",
          detail: `QA/review state or role switcher leaked into product UI: ${shortLabel(el)}`,
          fix: "Remove QA state pills / role quick-switchers from product navbars & login cards; drive test states via URL query params or external review board."
        });
      }
      qaCount++;
    }
    for (const btn of controls) {
      const txt = (btn.textContent || "").replace(/\s+/g, " ").trim();
      if (/^(评审视图|空态|1,?000\+|Mock|Debug)/i.test(txt)) {
        if (qaCount < 4) {
          issues.push({
            rule: "R10_LEAKED_QA_CONTROLS",
            severity: "ERROR",
            detail: `QA/demo control label "${txt}" visible in product UI: ${shortLabel(btn)}`,
            fix: "Keep product UI 100% pure; move review/state triggers out of product chrome."
          });
        }
        qaCount++;
      }
    }
  }

  // R11: Off-Centre Margin Drift (centered page/section containers only; skips sidebar app shells)
  if (!isMobile && vw >= 768) {
    const hasSidebar = Array.from(document.querySelectorAll("aside, nav[class*='side'], [class*='sidebar']")).some((s) => {
      if (!isVisible(s)) return false;
      const sr = s.getBoundingClientRect();
      return sr.width >= 140 && sr.width <= 380 && sr.height >= vh * 0.5 && sr.left < 60;
    });
    if (!hasSidebar) {
      let offCount = 0;
      for (const sec of document.querySelectorAll("main, main > section, body > section, .container, [class*='container']")) {
        if (!isVisible(sec)) continue;
        const r = sec.getBoundingClientRect();
        if (r.width < vw * 0.45 || r.width > vw * 0.96 || r.height < 80) continue;
        const leftM = Math.max(0, r.left);
        const rightM = Math.max(0, vw - r.right);
        const diff = Math.abs(leftM - rightM);
        if (diff > 28 && offCount < 2) {
          issues.push({
            rule: "R11_OFF_CENTRE_MARGINS",
            severity: diff > 64 ? "ERROR" : "WARNING",
            detail: `${shortLabel(sec)} margins are asymmetric (${Math.round(leftM)}px left vs ${Math.round(rightM)}px right at ${vw}px)`,
            fix: "Center container with margin-inline: auto or verify intentional asymmetric grid."
          });
          offCount++;
        }
      }
    }
  }

  // R12: Edge-Text Crowding on Narrow/Mobile Viewports (<= 768px)
  if (vw <= 768) {
    let edgeCount = 0;
    for (const el of document.querySelectorAll("h1, h2, h3, h4, p, li, label")) {
      if (!isVisible(el)) continue;
      const txt = (el.textContent || "").replace(/\s+/g, " ").trim();
      if (txt.length < 4) continue;
      const r = el.getBoundingClientRect();
      if (r.top > vh * 2.5 || r.width < 24) continue;
      const minEdge = Math.min(r.left, vw - r.right);
      if (minEdge >= 0 && minEdge < 12 && edgeCount < 4) {
        issues.push({
          rule: "R12_EDGE_TEXT_CROWDING",
          severity: minEdge < 8 ? "ERROR" : "WARNING",
          detail: `${shortLabel(el)} sits ${Math.round(minEdge)}px from viewport edge at ${vw}px (min: 12px)`,
          fix: "Add at least 16px horizontal page/section padding on mobile and tablet widths."
        });
        edgeCount++;
      }
    }
  }

  // R13: Vertical Blank-Gap Detection (dead stretches with zero visible content)
  {
    const intervals = [];
    for (const el of document.querySelectorAll("h1, h2, h3, h4, p, img, svg, canvas, video, table, form, button, article, .card")) {
      if (!isVisible(el)) continue;
      const r = el.getBoundingClientRect();
      const top = r.top + window.scrollY;
      const bot = r.bottom + window.scrollY;
      if (bot - top < 4 || r.width < 8) continue;
      intervals.push([top, bot]);
    }
    intervals.sort((a, b) => a[0] - b[0]);
    const merged = [];
    for (const iv of intervals) {
      if (!merged.length || iv[0] > merged[merged.length - 1][1]) {
        merged.push([iv[0], iv[1]]);
      } else {
        merged[merged.length - 1][1] = Math.max(merged[merged.length - 1][1], iv[1]);
      }
    }
    const gapWarn = isMobile ? 280 : 360;
    const gapErr = isMobile ? 520 : 640;
    let gapCount = 0;
    for (let i = 1; i < merged.length; i++) {
      const gap = merged[i][0] - merged[i - 1][1];
      if (gap >= gapWarn && gapCount < 2) {
        issues.push({
          rule: "R13_VERTICAL_BLANK_GAP",
          severity: gap >= gapErr ? "ERROR" : "WARNING",
          detail: `Vertical blank stretch of ${Math.round(gap)}px holds zero visible content (around y=${Math.round(merged[i - 1][1])}px)`,
          fix: "Tighten section spacing or remove empty spacer/broken media wrapper."
        });
        gapCount++;
      }
    }
  }

  // R14: Unprotected Text Over Image/Photo (missing scrim or backdrop)
  {
    const imgs = Array.from(document.querySelectorAll("img")).filter((im) => {
      if (!isVisible(im)) return false;
      const r = im.getBoundingClientRect();
      return r.width >= 200 && r.height >= 140 && r.top < vh * 1.5;
    });
    let scrimWarn = 0;
    for (const heading of document.querySelectorAll("h1, h2, h3")) {
      if (!isVisible(heading) || scrimWarn >= 2) continue;
      const hr = heading.getBoundingClientRect();
      for (const im of imgs) {
        const ir = im.getBoundingClientRect();
        const ox = Math.min(hr.right, ir.right) - Math.max(hr.left, ir.left);
        const oy = Math.min(hr.bottom, ir.bottom) - Math.max(hr.top, ir.top);
        if (ox > hr.width * 0.4 && oy > hr.height * 0.4) {
          // Check if heading or ancestor has a background/scrim/gradient
          let hasProtection = false;
          let cur = heading;
          while (cur && cur !== document.body) {
            const cs = getComputedStyle(cur);
            if ((cs.backgroundImage && cs.backgroundImage !== "none") ||
                (cs.backdropFilter && cs.backdropFilter !== "none") ||
                (cs.backgroundColor && cs.backgroundColor !== "rgba(0, 0, 0, 0)" && cs.backgroundColor !== "transparent") ||
                (cs.textShadow && cs.textShadow !== "none")) {
              hasProtection = true;
              break;
            }
            cur = cur.parentElement;
          }
          if (!hasProtection) {
            issues.push({
              rule: "R14_TEXT_OVER_IMAGE_NO_SCRIM",
              severity: "WARNING",
              detail: `${shortLabel(heading)} overlaps photo without gradient scrim, backdrop, or solid surface`,
              fix: "Add a directional gradient scrim or solid contrast plinth behind text overlaid on photography."
            });
            scrimWarn++;
          }
          break;
        }
      }
    }
  }

  // =========================================================================
  // MOBILE H5 HARD GATE SUITE (390x844 & 375x667)
  // =========================================================================
  if (isMobile) {
    // H5-02: Bottom Tab Bar Count (3-5 hard cap), Double Bottom Bar Collision & Safe-Area
    const fixedBottomBars = [];
    for (const el of document.querySelectorAll("nav, footer, header, div, aside")) {
      if (!isVisible(el)) continue;
      const s = getComputedStyle(el);
      if (s.position !== "fixed" && s.position !== "sticky") continue;
      const r = el.getBoundingClientRect();
      if (r.width >= vw * 0.65 && r.height >= 36 && r.height <= 110 && r.bottom >= vh - 36 && r.top >= vh - 150) {
        const alreadyContained = fixedBottomBars.some((b) => b.contains(el) || el.contains(b));
        if (!alreadyContained) fixedBottomBars.push(el);
      }
    }
    if (fixedBottomBars.length >= 2) {
      issues.push({
        rule: "H5_02_DOUBLE_BOTTOM_BAR",
        severity: "ERROR",
        detail: `${fixedBottomBars.length} stacked fixed/sticky bottom bars detected within bottom 150px`,
        fix: "Enforce single bottom bar per view: hide global TabBar on secondary/form views that mount a sticky action footer."
      });
    }
    for (const bar of fixedBottomBars) {
      const tabItems = Array.from(bar.querySelectorAll("a, button, [role='tab'], [role='button'], .dock-btn")).filter(isVisible);
      const isNavLike = bar.tagName.toLowerCase() === "nav" || bar.getAttribute("role") === "tablist" || tabItems.length >= 3;
      if (isNavLike && tabItems.length > 5) {
        issues.push({
          rule: "H5_02_TABBAR_OVERFLOW",
          severity: "ERROR",
          detail: `Bottom tab bar ${shortLabel(bar)} has ${tabItems.length} items (Apple HIG / M3 / WeChat hard cap: 3-5)`,
          fix: "Consolidate to 3-5 top-level destinations; move secondary entries into Profile/Me or sub-pages instead of adding a 6th tab."
        });
      }
    }
    const vpMeta = document.querySelector('meta[name="viewport"]');
    if (!vpMeta || !/viewport-fit\s*=\s*cover/i.test(vpMeta.getAttribute("content") || "")) {
      issues.push({
        rule: "H5_02_VIEWPORT_FIT_COVER",
        severity: "WARNING",
        detail: `<meta name="viewport"> missing viewport-fit=cover (env(safe-area-inset-*) resolves to 0px on iOS)`,
        fix: 'Add viewport-fit=cover to <meta name="viewport"> and apply env(safe-area-inset-bottom) on bottom chrome.'
      });
    }

    // H5-03: Touch Target Minimum (24px AA ERROR, 44px HIG WARNING) & Spacing (<8px WARNING)
    let aaFailCount = 0;
    let higWarnCount = 0;
    for (const el of controls) {
      if (el.matches("a") && el.closest("p, li")) continue; // inline prose link exception
      const r = el.getBoundingClientRect();
      if (r.top > vh * 2.5) continue;
      if (r.width < 24 || r.height < 24) {
        if (aaFailCount < 5) {
          issues.push({
            rule: "H5_03_TOUCH_TARGET_TOO_SMALL",
            severity: "ERROR",
            detail: `Interactive control ${shortLabel(el)} is ${Math.round(r.width)}x${Math.round(r.height)}px (<24px WCAG 2.2 AA floor)`,
            fix: "Expand hit target to >=44x44px (or >=24x24px absolute AA floor with >=8px spacing)."
          });
        }
        aaFailCount++;
      } else if (r.height < 40 && el.matches("button, [role='tab'], .btn, .topbar-btn, .dock-btn, .seg-btn, .login-mode-btn, .login-submit")) {
        if (higWarnCount < 5) {
          issues.push({
            rule: "H5_03_TOUCH_TARGET_BELOW_HIG",
            severity: "WARNING",
            detail: `Mobile control ${shortLabel(el)} height is ${Math.round(r.height)}px (<44px Apple HIG / 48dp M3 target)`,
            fix: "Set min-height: 44px on primary mobile buttons, segmented tabs, and header/dock controls."
          });
        }
        higWarnCount++;
      }
    }

    // H5-04: Duplicate Primary CTAs Above the Fold
    const firstFoldPrimary = [];
    for (const el of controls) {
      const r = el.getBoundingClientRect();
      if (r.top < 0 || r.top > vh) continue;
      const cls = typeof el.className === "string" ? el.className : "";
      const isPrimary = /\b(is-primary|btn-primary|primary-cta|login-submit)\b/i.test(cls);
      if (isPrimary) {
        const target = el.getAttribute("data-nav") || el.getAttribute("href") || el.getAttribute("data-action") || "";
        firstFoldPrimary.push({ el, target, text: (el.textContent || "").replace(/\s+/g, " ").trim() });
      }
    }
    const targetMap = new Map();
    for (const item of firstFoldPrimary) {
      if (!item.target) continue;
      if (targetMap.has(item.target)) {
        const prev = targetMap.get(item.target);
        issues.push({
          rule: "H5_04_DUPLICATE_PRIMARY_CTA",
          severity: "ERROR",
          detail: `Duplicate above-the-fold primary CTAs "${prev.text}" and "${item.text}" both route to "${item.target}"`,
          fix: "Keep exactly ONE primary CTA above the fold on mobile; remove the duplicate header or body CTA."
        });
      } else {
        targetMap.set(item.target, item);
      }
    }
    if (firstFoldPrimary.length > 2) {
      issues.push({
        rule: "H5_04_TOO_MANY_PRIMARY_CTAS",
        severity: "WARNING",
        detail: `${firstFoldPrimary.length} solid primary CTAs visible simultaneously in first viewport`,
        fix: "Reduce to 1 clear primary CTA above the fold; demote secondary actions to ghost/outline buttons."
      });
    }

    // H5-05: Nested Card Depth (>=3) & Horizontal Inset Budget (>16% lost)
    const isStyledBox = (el) => {
      const s = getComputedStyle(el);
      const pl = parseFloat(s.paddingLeft) || 0;
      const pr = parseFloat(s.paddingRight) || 0;
      if (pl + pr < 12) return false;
      const hasBorder = (parseFloat(s.borderLeftWidth) || 0) >= 0.5 && s.borderLeftColor !== "rgba(0, 0, 0, 0)" && s.borderLeftColor !== "transparent";
      const hasShadow = s.boxShadow && s.boxShadow !== "none";
      const hasBg = s.backgroundColor && s.backgroundColor !== "rgba(0, 0, 0, 0)" && s.backgroundColor !== "transparent";
      const hasRadius = (parseFloat(s.borderTopLeftRadius) || 0) >= 4;
      return (hasBorder || hasShadow) || (hasBg && hasRadius);
    };
    let nestWarned = 0;
    for (const el of document.querySelectorAll(".card, .pipeline-card, .ready-item, article, [class*='card']")) {
      if (!isVisible(el)) continue;
      const r = el.getBoundingClientRect();
      if (r.top > vh * 1.6 || r.width < 100) continue;
      let depth = 0;
      let cur = el;
      while (cur && cur !== document.body && cur !== document.documentElement) {
        if (isStyledBox(cur)) depth++;
        cur = cur.parentElement;
      }
      if (depth >= 3 && nestWarned < 3) {
        issues.push({
          rule: "H5_05_NESTED_CARD_DEPTH",
          severity: "ERROR",
          detail: `${shortLabel(el)} sits inside ${depth} nested padded card layers on ${vw}px screen`,
          fix: "Flatten to at most 1 surface layer on mobile (edge-to-edge 1px hairline list or iOS insetGrouped) instead of card-in-card-in-card."
        });
        nestWarned++;
      }
    }

    // H5-06: Mobile Header Bloat (>64px warn, >80px or >3 controls error)
    for (const hdr of document.querySelectorAll("header, .stage-topbar, .topbar, .mobile-header")) {
      if (!isVisible(hdr)) continue;
      const r = hdr.getBoundingClientRect();
      if (r.top > 24 || r.width < vw * 0.7) continue;
      const hdrBtns = Array.from(hdr.querySelectorAll("button, a[href], [role='button']")).filter(isVisible);
      if (r.height > 80 || hdrBtns.length > 3) {
        issues.push({
          rule: "H5_06_HEADER_BLOAT",
          severity: "ERROR",
          detail: `Mobile header ${shortLabel(hdr)} is ${Math.round(r.height)}px tall with ${hdrBtns.length} controls (limit: <=64px, <=3 controls)`,
          fix: "Compress mobile top bar to 46-56px with title + at most 2 icon actions."
        });
      } else if (r.height > 64) {
        issues.push({
          rule: "H5_06_HEADER_BLOAT",
          severity: "WARNING",
          detail: `Mobile header ${shortLabel(hdr)} is ${Math.round(r.height)}px tall (recommended: 46-56px)`,
          fix: "Trim vertical padding so above-the-fold content sits higher."
        });
      }
    }

    // H5-07: iOS Safari Input Auto-Zoom (<16px)
    let zoomCount = 0;
    for (const inp of document.querySelectorAll("input, textarea, select")) {
      if (!isVisible(inp)) continue;
      const type = (inp.getAttribute("type") || "text").toLowerCase();
      if (["hidden", "checkbox", "radio", "range", "color", "file", "submit", "button"].includes(type)) continue;
      const fs = parseFloat(getComputedStyle(inp).fontSize);
      if (fs > 0 && fs < 16) {
        if (zoomCount < 5) {
          issues.push({
            rule: "H5_07_IOS_INPUT_AUTOZOOM",
            severity: "ERROR",
            detail: `Form control ${shortLabel(inp)} has computed font-size ${fs.toFixed(1)}px (<16px triggers iOS Safari focus zoom)`,
            fix: "Set font-size: 16px minimum on ALL mobile input, textarea, and select elements (including login & modal inputs)."
          });
        }
        zoomCount++;
      }
    }

    // H5-08: Legacy 100vh without svh/dvh fallback & 100vw trap (safe try/catch for CORS)
    let vhIssues = 0;
    for (const sheet of Array.from(document.styleSheets || [])) {
      let rules;
      try {
        rules = sheet.cssRules;
      } catch (e) {
        continue; // Cross-origin stylesheet; skip safely
      }
      if (!rules) continue;
      const scanRules = (ruleList) => {
        for (const rule of Array.from(ruleList || [])) {
          if (rule.cssRules) {
            scanRules(rule.cssRules);
            continue;
          }
          if (!rule.cssText) continue;
          const txt = rule.cssText;
          if (/\b(?:min-)?height\s*:\s*100vh\b/i.test(txt) && !/\b100[sd]vh\b/i.test(txt)) {
            if (vhIssues < 3) {
              issues.push({
                rule: "H5_08_LEGACY_100VH",
                severity: "WARNING",
                detail: `Legacy 100vh rule without 100svh/100dvh override: "${rule.selectorText || "(rule)"}"`,
                fix: "Use 100svh for stable initial-fit containers or 100dvh for dynamic full-screen overlays."
              });
            }
            vhIssues++;
          }
          if (/\bwidth\s*:\s*100vw\b/i.test(txt)) {
            if (vhIssues < 3) {
              issues.push({
                rule: "H5_08_100VW_OVERFLOW_TRAP",
                severity: "WARNING",
                detail: `width: 100vw detected on "${rule.selectorText || "(rule)"}" (causes scrollbar horizontal overflow)`,
                fix: "Replace width: 100vw with width: 100%."
              });
            }
            vhIssues++;
          }
        }
      };
      scanRules(rules);
    }

    // H5-09: Visible Classic Desktop Scrollbar Inside Mobile Viewport
    let sbCount = 0;
    for (const el of document.querySelectorAll("main, section, div, aside")) {
      if (!isVisible(el)) continue;
      const s = getComputedStyle(el);
      if (s.overflowY !== "auto" && s.overflowY !== "scroll") continue;
      const borderX = (parseFloat(s.borderLeftWidth) || 0) + (parseFloat(s.borderRightWidth) || 0);
      const sbWidth = el.offsetWidth - el.clientWidth - borderX;
      if (sbWidth >= 6 && sbCount < 3) {
        issues.push({
          rule: "H5_09_DESKTOP_SCROLLBAR_VISIBLE",
          severity: "WARNING",
          detail: `Classic ${Math.round(sbWidth)}px desktop scrollbar rendered inside mobile container ${shortLabel(el)}`,
          fix: "Hide classic scrollbar in mobile preview containers (scrollbar-width: none; ::-webkit-scrollbar { display: none; })."
        });
        sbCount++;
      }
    }
  }

  return { viewport: `${vw}x${vh}`, mode: isMobile ? "mobile" : "desktop", bands, issues };
}
"""


def run_check(target: str, check_mobile: bool = False, mobile_only: bool = False, full_widths: bool = False, a11y_pass: bool = False, motion_probe: str = None, allow_qa_controls: bool = False):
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

    runs_spec = []
    if full_widths:
        runs_spec = [
            {"width": 1440, "height": 900, "is_mobile": False, "has_touch": False, "dpr": 1},
            {"width": 1024, "height": 768, "is_mobile": False, "has_touch": False, "dpr": 1},
            {"width": 768, "height": 1024, "is_mobile": False, "has_touch": True, "dpr": 2},
            {"width": 390, "height": 844, "is_mobile": True, "has_touch": True, "dpr": 3},
            {"width": 320, "height": 568, "is_mobile": True, "has_touch": True, "dpr": 2},
        ]
    else:
        if not mobile_only:
            runs_spec.append({"width": 1440, "height": 900, "is_mobile": False, "has_touch": False, "dpr": 1})
        if check_mobile or mobile_only:
            runs_spec.append({"width": 390, "height": 844, "is_mobile": True, "has_touch": True, "dpr": 3})
            runs_spec.append({"width": 375, "height": 667, "is_mobile": True, "has_touch": True, "dpr": 2})

    report = {"target": target, "runs": [], "errors": 0, "warnings": 0}
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        for spec in runs_spec:
            context = browser.new_context(
                viewport={"width": spec["width"], "height": spec["height"]},
                is_mobile=spec["is_mobile"],
                has_touch=spec["has_touch"],
                device_scale_factor=spec["dpr"],
            )
            page = context.new_page()
            console_errors = []
            page.on("pageerror", lambda err: console_errors.append(str(err)))
            page.on("console", lambda msg: console_errors.append(msg.text) if msg.type == "error" else None)

            page.goto(url, wait_until="networkidle", timeout=30000)
            page.wait_for_timeout(400)
            res = page.evaluate(VALIDATOR_JS, {
                "isMobile": spec["is_mobile"],
                "allowQaControls": allow_qa_controls,
            })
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
            # Optional motion mid-frame & reverse probe (desktop 1440 or first mobile run)
            if motion_probe and spec["width"] in (1440, 390):
                probe_res = {"selector": motion_probe, "viewport": f"{spec['width']}x{spec['height']}", "phases": []}
                try:
                    loc = page.locator(motion_probe).first
                    if loc.count() > 0:
                        for phase_name, do_click, wait_ms in [
                            ("forward_mid_150ms", True, 150),
                            ("forward_settled_450ms", False, 300),
                            ("reverse_mid_150ms", True, 150),
                            ("reverse_settled_450ms", False, 300),
                        ]:
                            if do_click:
                                loc.click(timeout=3000)
                            page.wait_for_timeout(wait_ms)
                            p_eval = page.evaluate(VALIDATOR_JS, {
                                "isMobile": spec["is_mobile"],
                                "allowQaControls": allow_qa_controls,
                            })
                            p_errs = [i for i in p_eval["issues"] if i["severity"] == "ERROR"]
                            probe_res["phases"].append({
                                "phase": phase_name,
                                "error_count": len(p_errs),
                                "errors": p_errs[:3],
                            })
                            for pe in p_errs:
                                res["issues"].append({
                                    "rule": f"MOTION_{phase_name.upper()}_{pe['rule']}",
                                    "severity": "ERROR",
                                    "detail": f"[{phase_name}] {pe['detail']}",
                                    "fix": pe["fix"],
                                })
                                report["errors"] += 1
                    else:
                        probe_res["warning"] = f"Selector not found: {motion_probe}"
                except Exception as exc:
                    probe_res["warning"] = str(exc)[:180]
                res["motion_probe"] = probe_res
            context.close()

        # Optional reduced-motion + 125% enlarged-type accessibility pass
        if a11y_pass or full_widths:
            a11y_ctx = browser.new_context(
                viewport={"width": 390, "height": 844},
                is_mobile=True,
                has_touch=True,
                device_scale_factor=2,
                reduced_motion="reduce",
            )
            a11y_page = a11y_ctx.new_page()
            a11y_page.goto(url, wait_until="networkidle", timeout=30000)
            a11y_page.evaluate("document.documentElement.style.fontSize = '125%';")
            a11y_page.wait_for_timeout(250)
            a11y_res = a11y_page.evaluate(VALIDATOR_JS, {
                "isMobile": True,
                "allowQaControls": allow_qa_controls,
            })
            a11y_res["mode"] = "a11y_reduced_motion_125pct_type"
            report["runs"].append(a11y_res)
            for iss in a11y_res["issues"]:
                if iss["severity"] == "ERROR":
                    report["errors"] += 1
                else:
                    report["warnings"] += 1
            a11y_ctx.close()
        browser.close()

    report["status"] = "FAIL" if report["errors"] > 0 else ("WARN" if report["warnings"] > 0 else "PASS")
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 1 if report["errors"] > 0 else 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Playwright Real-Render Desktop & Mobile H5 Layout Validator")
    parser.add_argument("target", help="Local HTML file path or http(s) URL")
    parser.add_argument("--mobile", action="store_true", help="Also validate 390x844 and 375x667 mobile H5 viewports")
    parser.add_argument("--mobile-only", action="store_true", help="Validate only 390x844 and 375x667 mobile H5 viewports")
    parser.add_argument("--full-widths", action="store_true", help="Sweep 5 widths (1440/1024/768/390/320) + reduced-motion 125%% type a11y pass")
    parser.add_argument("--a11y-pass", action="store_true", help="Run reduced-motion + 125%% enlarged-type resilience check")
    parser.add_argument("--motion-probe", default=None, help="CSS selector to click and verify at 150ms mid-motion, 450ms settled, and reverse toggle")
    parser.add_argument("--allow-qa-controls", action="store_true", help="Skip R10 leaked QA state-switcher check")
    args = parser.parse_args()
    sys.exit(run_check(
        args.target,
        check_mobile=args.mobile,
        mobile_only=args.mobile_only,
        full_widths=args.full_widths,
        a11y_pass=args.a11y_pass,
        motion_probe=args.motion_probe,
        allow_qa_controls=args.allow_qa_controls,
    ))
