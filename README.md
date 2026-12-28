# frontend-redesign-architect

English | [简体中文](./README.zh-CN.md)

An **all-in-one** open-source Agent Skill for Claude Code, Codex, Cursor, Gemini, and other coding agents that leads an end-to-end **frontend UI/UX redesign & commercial visual asset pipeline** — without directly editing your local source code.

> **Core Philosophy**: A real commercial frontend is **50% layout & interaction code + 50% visual digital assets**. This skill never blindly copies broken legacy layouts, never forces plain utility styling onto public-facing commercial apps, and never ships gray placeholder boxes or generic single-weight line icons.

## What It Does End-to-End

1. **Step -1 — Codebase Discovery & Multi-Role Live Capture (`references/live-browser-capture.md`)**
   - Read-only scans your routes, multi-role portals (User / Partner / Admin / third-party staff workbenches), and UI states.
   - Asks explicit permission before initializing non-prod test accounts or test quotas.
   - Captures `1440×900` (`dpr=1`) full-state screenshots + lightweight JS render telemetry via any browser tool (`ego-browser`, Playwright, Chrome DevTools MCP), with graceful fallback to uploaded screenshots.
2. **Step 0 — Purpose Interrogation (`references/product-interrogation.md`)**
   - Asks only about **product intent, core workflows, and data scale** — never dumps UI design choices back on the user.
3. **Step 1 — Mandatory Original Screenshot Annotation & Diagnosis**
   - Overlays numbered defect annotations directly on the real captured/uploaded screenshots, diagnosing IA, interaction, visual, and missing-asset gaps.
4. **Step 2 — 5 Zero-Reference 9/10 Craft Archetypes + Role-Aware Tiering (`references/master-archetypes.md`)**
   - Routes products by DNA across 5 craft archetypes — including **Archetype E: Commercial Visual Studio** (rich-media Bento cards, WYSIWYG previews, first-glance wow + effortless usability) with automatic **Role-Aware Aesthetic Tiering** across C-end / Partner / Admin portals and a strict **Full-Detail Fidelity Rule**.
5. **Step 2.5 — 7-Layer Commercial Visual Asset Pipeline (NEW)**
   - **`references/visual-asset-pipeline.md`**: Mandatory *Visual Asset Manifest* before coding, crop-safe framing (`object-position`), WCAG contrast scrims for text-over-photo, material-derived palettes, and commercial-safe CJK/Latin typography rules (T0/T1/T2 licensing, Latin-first stacking, zero fake Chinese italics).
   - **`references/icon-and-svg-system.md`**: From-scratch **Original Icon Libraries** (8 commercial styles including Duotone, Soft 3D Gradient, Glossy App Icon; tiered icon hierarchy; sample-first light/dark approval; optical filled active states; transparent cutouts) + cohesive **Abstract UI Spot SVGs** (8 canonical layouts bound to `--il-*` dual-theme CSS variables with unique ID suffixing).
   - **`references/brand-motion-and-3d.md`**: **Brand Logo vector craft** (monochrome silhouette & 16px favicon legibility tests), **Animated SVG Logos** (stroke draw-on & staggered geometry), **Purposeful Commercial Motion** (hover-to-play previews, audio waveforms, AI generation shimmers), **Lightweight 3D** (CSS 3D perspective + pointer-tracked specular light, 1-context WebGL budget, `prefers-reduced-motion` fallback), and subtle **Surface Textures** (SVG noise & radial-masked dot grids).
6. **Step 3–5 — Full-Detail Interactive Prototype, Dual Audit Gates & Local AI Handoff**
   - Delivers a single-file interactive HTML prototype preserving 100% of real business details.
   - Runs **two zero-dependency Python 3 audit gates**:
     - `scripts/slop_audit.py` — catches AI slop, bare colors, purple gradients, banned animations, accessibility gaps.
     - `scripts/asset_audit.py` — catches duplicate inline SVG IDs, opaque white fake icon cutouts, placeholder/empty images, missing `prefers-reduced-motion`, multiple WebGL contexts, and CJK font/italic issues.
   - Outputs structured refactor instructions for your local coding AI with a mandatory **Post-Refactor Live Browser Visual Gate**.

## Repository Structure

```text
frontend-redesign-architect/
├── SKILL.md                             # All-in-one master workflow & progressive router
├── README.md                            # English documentation
├── README.zh-CN.md                      # Simplified Chinese documentation
├── LICENSE                              # MIT License
├── references/
│   ├── live-browser-capture.md          # Step -1 codebase scan, multi-role capture & post-refactor gate
│   ├── product-interrogation.md         # Step 0 intent/scale interrogation & IA hard gates
│   ├── master-archetypes.md             # 5 craft archetypes (incl. Commercial Visual Studio) & role tiering
│   ├── visual-asset-pipeline.md         # 7-layer commercial asset pipeline, crop/contrast & CJK typography
│   ├── icon-and-svg-system.md           # From-scratch original icons & dual-theme abstract UI spot SVGs
│   ├── brand-motion-and-3d.md           # Brand/animated SVG logos, commercial motion, 3D & surface textures
│   ├── anti-slop-floor.md               # Anti-AI-slop rules, surface tiers, physical shadows, concentric radii
│   └── craft-and-states.md              # Collapsible shell, ⌘K palette, 1000+ scale states, React Bits guide
└── scripts/
    ├── slop_audit.py                    # Executable anti-slop linter (Python 3, zero dependencies)
    └── asset_audit.py                   # Executable visual asset & SVG validator (Python 3, zero dependencies)
```

## Installation

Clone into your coding agent's skills directory:

```bash
# Claude Code (global)
git clone https://github.com/hengruiYchuan/frontend-redesign-architect.git ~/.claude/skills/frontend-redesign-architect

# Codex / Universal Agent Skills (global)
git clone https://github.com/hengruiYchuan/frontend-redesign-architect.git ~/.agents/skills/frontend-redesign-architect

# Project-local (Cursor / Claude Code)
git clone https://github.com/hengruiYchuan/frontend-redesign-architect.git .claude/skills/frontend-redesign-architect
```

To update an existing installation:

```bash
git -C ~/.claude/skills/frontend-redesign-architect pull origin main
```

## Running the Audit Scripts

```bash
python3 scripts/slop_audit.py path/to/prototype.html
python3 scripts/asset_audit.py path/to/prototype.html
```

## License

MIT
