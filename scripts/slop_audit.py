#!/usr/bin/env python3
"""
Static Anti-AI-Slop & Physical Craft Auditor for HTML prototypes.
Three-tier model:
  - FLOOR (hard fail, zero waivers): engineering, accessibility, honesty, token hygiene.
  - REFLEX (soft gate): frequency-aware AI default checks; overridable via inline waiver:
      <!-- arch-waive REFLEX-01: editorial brand header uses single tracked kicker -->
"""
import re
import sys
from pathlib import Path


def strip_token_blocks(html: str) -> str:
    """Remove :root { ... } and theme variable blocks before scanning raw hex."""
    cleaned = re.sub(r"(:root|\.dark|\[data-theme=['\"](?:dark|light)['\"]\])\s*\{[^}]*\}", "", html, flags=re.S)
    cleaned = re.sub(r"<script\b[^>]*>.*?</script>", "", cleaned, flags=re.S)
    return cleaned


def parse_waivers(html: str) -> dict[str, str]:
    """Parse inline waivers: <!-- arch-waive RULE-ID: reason -->"""
    waivers = {}
    for m in re.finditer(r"<!--\s*arch-waive\s+([A-Z]+-\d+)\s*:\s*([^>]+?)\s*-->", html):
        waivers[m.group(1).strip()] = m.group(2).strip()
    return waivers


def audit_html(path: Path) -> int:
    text = path.read_text(encoding="utf-8")
    waivers = parse_waivers(text)
    fails = []
    reflexes = []
    waived = []

    def add_reflex(rule_id: str, msg: str) -> None:
        if rule_id in waivers:
            waived.append(f"{rule_id}: {waivers[rule_id]}")
        else:
            reflexes.append(f"{rule_id}: {msg}")

    # --- TIER 1: THE FLOOR (FAIL, NON-WAIVABLE) ---
    if ":root" not in text:
        fails.append("FLOOR-01: Missing :root CSS token block.")

    if re.search(r"transition\s*:\s*all\b|transition-all\b", text):
        fails.append("FLOOR-02: Found 'transition: all' or 'transition-all'. Animate only specific properties.")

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
    if len(non_bw) > 2 and "FLOOR-07" not in waivers:
        fails.append(f"FLOOR-07: Found {len(non_bw)} raw hex colors outside :root/theme token blocks ({non_bw[:5]}).")

    if re.search(r"from-blue-\d+\s+to-(purple|indigo|violet)-\d+|linear-gradient\([^)]*(#2563eb|#3b82f6)[^)]*(#4f46e5|#7c3aed|#8b5cf6)", text, flags=re.I):
        if "FLOOR-08" in waivers:
            waived.append(f"FLOOR-08: {waivers['FLOOR-08']}")
        else:
            fails.append("FLOOR-08: Detected unprompted blue-to-purple/indigo AI gradient. Use domain palette or waive with brand rationale.")

    surface_tokens = set(re.findall(r"--(?:bg|surface)[a-zA-Z0-9_-]*", text))
    if len(surface_tokens) < 3:
        fails.append(f"FLOOR-09: Only {len(surface_tokens)} surface tokens found. Define a 3-4 level surface ladder.")

    # --- TIER 2: REFLEX GATES (FREQUENCY-AWARE & WAIVABLE) ---
    eyebrow_hits = re.findall(r"tracking-widest|tracking-wider[^>]*uppercase|uppercase[^>]*tracking-wider", text)
    if len(eyebrow_hits) >= 4:
        add_reflex("REFLEX-01", f"Detected {len(eyebrow_hits)} tracked-uppercase eyebrow patterns (frequency >= 4).")

    if re.search(r"ease-in\b(?!-out)", text):
        add_reflex("REFLEX-02", "Found 'ease-in' easing curve; prefer 'ease-out' or custom cubic-bezier for responsive UI.")

    nested_cards = re.findall(r"rounded-2xl[^>]*border[\s\S]{0,600}?rounded-xl[^>]*border", text)
    if len(nested_cards) >= 2:
        add_reflex("REFLEX-03", f"Possible repeated card-inside-card nesting ({len(nested_cards)} occurrences).")

    dot_chains = [ln.strip()[:80] for ln in text.splitlines() if ln.count("·") >= 3 and "title" not in ln.lower() and "读题" not in ln]
    if dot_chains:
        add_reflex("REFLEX-04", f"Found {len(dot_chains)} long middle-dot meta chains (>=3 dots).")

    cliches = re.findall(r"\b(Elevate|Seamless|Unleash|Next-Gen|Revolutionize|Supercharge|Game-Changing|Acme|John Doe)\b", text, flags=re.I)
    if cliches:
        add_reflex("REFLEX-05", f"Found AI cliché copy: {sorted(set(cliches))}.")

    cheesy_cn = re.findall(r"(琉璃微光|信号暗房|量子极简|赛博流光|星际暗房)", text)
    if cheesy_cn:
        add_reflex("REFLEX-06", f"Found cheesy AI design-language name: {sorted(set(cheesy_cn))}.")

    blur_blobs = re.findall(r"blur\(\s*(8[0-9]|9[0-9]|[1-9]\d{2,})px\s*\)", text)
    if len(blur_blobs) >= 2:
        add_reflex("REFLEX-07", f"Found {len(blur_blobs)} giant background glow blobs (blur >= 80px).")

    cn_copy_slop = re.findall(r"(全链路赋能|一站式打造|颠覆性体验|重塑未来|重新定义|极致丝滑|智能赋能|释放无限可能|开启全新篇章)", text)
    if cn_copy_slop:
        add_reflex("REFLEX-08", f"Found Chinese AI-slop marketing copy: {sorted(set(cn_copy_slop))}. See references/ux-copywriting-craft.md.")

    print(f"=== Slop Audit: {path.name} ===")
    for w in waived:
        print(f"  [WAIVED] {w}")
    if not fails and not reflexes:
        print("PASS: 0 FAIL, 0 REFLEX. Clean craft!")
        return 0

    for f in fails:
        print(f"  [FAIL]   {f}")
    for r in reflexes:
        print(f"  [REFLEX] {r}")
    print(f"Summary: {len(fails)} FAIL, {len(reflexes)} REFLEX, {len(waived)} WAIVED.")
    return 1 if fails else 0


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 slop_audit.py <path-to-html>")
        sys.exit(2)
    sys.exit(audit_html(Path(sys.argv[1])))
