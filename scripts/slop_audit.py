#!/usr/bin/env python3
"""
Static Anti-AI-Slop & 9/10 Craft Auditor for HTML prototypes.
Checks Hard Floor (FAIL) and Reflex Gates (REFLEX) before handoff.
"""
import re
import sys
from pathlib import Path


def strip_token_blocks(html: str) -> str:
    """Remove :root { ... } and .dark { ... } CSS variable blocks before scanning raw hex."""
    cleaned = re.sub(r"(:root|\.dark|\[data-theme=['\"]dark['\"]\])\s*\{[^}]*\}", "", html, flags=re.S)
    cleaned = re.sub(r"<script\b[^>]*>.*?</script>", "", cleaned, flags=re.S)
    return cleaned


def audit_html(path: Path) -> int:
    text = path.read_text(encoding="utf-8")
    fails = []
    reflexes = []

    # --- THE FLOOR (FAIL) ---
    if ":root" not in text:
        fails.append("FLOOR-01: Missing :root CSS token block.")

    if re.search(r"transition\s*:\s*all\b|transition-all\b", text):
        fails.append("FLOOR-02: Found 'transition: all' or 'transition-all'. Animate only specific properties (transform, opacity, colors, shadow).")

    if ":focus-visible" not in text:
        fails.append("FLOOR-03: Missing :focus-visible keyboard focus styling.")

    if "prefers-reduced-motion" not in text:
        fails.append("FLOOR-04: Missing @media (prefers-reduced-motion: reduce) fallback.")

    if re.search(r"\b100vw\b", text):
        fails.append("FLOOR-05: Found '100vw' which risks horizontal scrollbars.")

    if "tabular-nums" not in text:
        fails.append("FLOOR-06: Missing 'tabular-nums' for numeric alignment.")

    css_and_markup = strip_token_blocks(text)
    raw_hexes = re.findall(r"#[0-9a-fA-F]{3,8}\b", css_and_markup)
    non_bw = [h for h in raw_hexes if h.lower() not in ("#fff", "#ffffff", "#000", "#000000")]
    if len(non_bw) > 2:
        fails.append(f"FLOOR-07: Found {len(non_bw)} raw hex colors outside :root/.dark token blocks ({non_bw[:5]}).")

    # Blue-to-purple/indigo AI cliché gradient detector
    if re.search(r"from-blue-\d+\s+to-(purple|indigo|violet)-\d+|linear-gradient\([^)]*(#2563eb|#3b82f6)[^)]*(#4f46e5|#7c3aed|#8b5cf6)", text, flags=re.I):
        fails.append("FLOOR-08: Detected AI cliché blue-to-purple/indigo gradient. Use a domain-grounded or archetype palette.")

    # Surface ladder check (must define at least 3 surface tokens)
    surface_tokens = set(re.findall(r"--(?:bg|surface)[a-zA-Z0-9_-]*", text))
    if len(surface_tokens) < 3:
        fails.append(f"FLOOR-09: Only {len(surface_tokens)} surface tokens found. Define a 3-4 level surface ladder (shell, stage/surface, subtle, hover).")

    # --- REFLEX GATES (REFLEX) ---
    if re.search(r"tracking-widest|tracking-wider[^>]*uppercase|uppercase[^>]*tracking-wider", text):
        reflexes.append("REFLEX-01: Detected tracked-uppercase eyebrow pattern (AI template tell).")

    if re.search(r"ease-in\b(?!-out)", text):
        reflexes.append("REFLEX-02: Found 'ease-in' easing curve; use 'ease-out' or custom cubic-bezier for responsive UI.")

    nested_cards = re.findall(r"rounded-2xl[^>]*border[\s\S]{0,600}?rounded-xl[^>]*border", text)
    if nested_cards:
        reflexes.append(f"REFLEX-03: Possible card-inside-card nesting ({len(nested_cards)} occurrences). Prefer clean spacing or surface ladder.")

    dot_chains = [ln.strip()[:80] for ln in text.splitlines() if ln.count("·") >= 3 and "title" not in ln.lower() and "读题" not in ln]
    if dot_chains:
        reflexes.append(f"REFLEX-04: Found {len(dot_chains)} long middle-dot meta chains (>=3 dots). Split primary/secondary alignment.")

    cliches = re.findall(r"\b(Elevate|Seamless|Unleash|Next-Gen|Acme|John Doe)\b", text, flags=re.I)
    if cliches:
        reflexes.append(f"REFLEX-05: Found AI cliché copy: {sorted(set(cliches))}.")

    cheesy_cn = re.findall(r"(琉璃微光|信号暗房|量子极简|赛博流光|星际暗房)", text)
    if cheesy_cn:
        reflexes.append(f"REFLEX-06: Found cheesy AI design-language name: {sorted(set(cheesy_cn))}. Use concrete product + craft naming.")

    if re.search(r"blur\(\s*(8[0-9]|9[0-9]|[1-9]\d{2,})px\s*\)", text):
        reflexes.append("REFLEX-07: Found giant background glow blob (blur >= 80px). Avoid decorative ambient blobs on workbenches.")

    print(f"=== Slop Audit: {path.name} ===")
    if not fails and not reflexes:
        print("PASS: 0 FAIL, 0 REFLEX. Clean 9/10 craft!")
        return 0

    for f in fails:
        print(f"  [FAIL]   {f}")
    for r in reflexes:
        print(f"  [REFLEX] {r}")
    print(f"Summary: {len(fails)} FAIL, {len(reflexes)} REFLEX.")
    return 1 if fails else 0


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 slop_audit.py <path-to-html>")
        sys.exit(2)
    sys.exit(audit_html(Path(sys.argv[1])))
