# frontend-redesign-architect

English | [简体中文](./README.zh-CN.md)

An **all-in-one** open-source Agent Skill for Claude Code, Codex, Cursor, Gemini, and other coding agents that leads an end-to-end **frontend UI/UX redesign, 7-layer commercial visual asset pipeline, and 9.5–10/10 signature craft workflow** — without directly editing your local source code.

> **Core Philosophy**: Clean code + complete visual assets get you to an **8/10 passable site**. Breaking through to a **9.5–10/10 unforgettable product** requires an original **Interaction Thesis**, a deliberate **Feeling Curve & One Engineered Peak**, bespoke **Signature Moves**, and **interruptible motion choreography**.

## What It Does End-to-End

0. **Mode B — Clean-Slate Total Rebuild (`references/clean-slate-rebuild.md`)**: Strict **Visual Quarantine** (zero legacy screenshots/CSS/layout anchoring) — extracts only a headless plain-text Content & Capability Inventory, redesigns 0-to-1 as a Day-0 commercial launch, passes the Anti-Anchoring Gate, and outputs a Preserve-API / Burn-and-Rebuild-UI handoff.
1. **Step -1 (Mode A) — Codebase Discovery & Multi-Role Live Capture (`references/live-browser-capture.md`)**: Scans routes/roles (User / Partner / Admin), requests non-prod test account/quota permission, captures `1440×900` (`dpr=1`) full-state screenshots + JS render telemetry via `ego-browser` / Playwright / Chrome DevTools MCP (with screenshot fallback).
2. **Step 0–1 — Purpose Interrogation & Mandatory Original Screenshot Annotation (`references/product-interrogation.md`)**: Asks only intent/workflows/scale; annotates numbered defects directly on real screenshots.
3. **Step 2 — 5 Zero-Reference Craft Archetypes + Role-Aware Tiering (`references/master-archetypes.md`)**: Includes **Archetype E: Commercial Visual Studio** with automatic role-aware tiering and 1:1 **Full-Detail Fidelity**.
4. **Step 2.1 — Director-Grade Visual Tension (`references/director-visual-tension.md`)**: Translates cinematography (Contrast & Affinity, Chiaroscuro), master architecture (Tadao Ando shadow-anchored light, Wright's Compression & Release), and Swiss poster scale (8:1–10:1) into 6 non-SaaS Hero architectures (`100svh` full-bleed cinema poster, floating viewfinder dock, 7:3 editorial asymmetry) with an Anti-Layout-Slop gate.
5. **Step 2.2 & 2.3 — Signature Craft & 4-Layer Interaction Engineering (`references/signature-craft-and-delight.md`, `references/interaction-engineering.md`)**:
   - **4-Layer Interaction Engineering**: Rauno's Invisible Details Checklist (`mousedown` menus, zero dead zones, flash-free theme swap, off-screen animation pause), Scroll Choreography & Shared-Element FLIP (`Lenis + GSAP ScrollTrigger`), Direct Manipulation physics gestures & full **10-State Component Contract**, plus open-source primitive mapping (`animate-ui`, `motion-primitives`, `magicui`, `cult-ui`, `react-bits`, `lenis`, `use-gesture`).
   - Declares a physical **Interaction Thesis**, per-section **Feeling Curve**, and **One Engineered Peak** (Hero-First Gate).
   - Enforces **1–2 bespoke Signature Moves** unique to the product domain (never generic hover lifts).
   - Balances three motion lenses (restraint × precision × delight) with **interruptible choreography** and an 8-recipe Micro-Delight Cookbook (Morphing Spring Pill, Mechanical Flip Counter, Live A/B Scrubber, Pointer-Tracked Specular Rim, SVG Path Draw-On, ±4° Tilt, Film Grain, Status Morph).
5. **Step 2.5 — 7-Layer Commercial Visual Asset Pipeline**:
   - `references/visual-asset-pipeline.md`: Visual Asset Manifest gate, crop-safe framing, WCAG contrast scrims, commercial CJK typography matrix (T0/T1/T2).
   - `references/icon-and-svg-system.md`: From-scratch **Original Icon Libraries** (8 commercial styles, tiered hierarchy, sample-first approval, optical filled active states, transparent cutouts) + dual-theme **Abstract UI Spot SVGs** (`--il-*` CSS variables, unique IDs).
   - `references/brand-motion-and-3d.md`: Brand Logo vector craft (monochrome & 16px tests), animated SVG logos, purposeful commercial motion, lightweight CSS 3D / 1-context WebGL, and surface textures.
6. **Step 3–5 — Interactive Prototype, Dual Audit Gates & Local AI Handoff**:
   - Audited by both **`scripts/slop_audit.py`** and **`scripts/asset_audit.py`** (zero-dependency Python 3).
   - Ships structured local AI refactor instructions + a mandatory **Post-Refactor Live Browser Visual Gate**.

## Installation

```bash
# Claude Code (global)
git clone https://github.com/hengruiYchuan/frontend-redesign-architect.git ~/.claude/skills/frontend-redesign-architect

# Codex / Universal Agent Skills (global)
git clone https://github.com/hengruiYchuan/frontend-redesign-architect.git ~/.agents/skills/frontend-redesign-architect

# Update existing installation
git -C ~/.claude/skills/frontend-redesign-architect pull origin main
```

## License

MIT
