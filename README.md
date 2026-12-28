# frontend-redesign-architect

English | [简体中文](./README.zh-CN.md)

An AI Agent Skill that leads an end-to-end **frontend UI/UX redesign workflow** from live full-stack web apps or existing screenshots—**without needing reference images** and **without directly touching local source code**.

Built to eliminate four common AI frontend failure modes:
1. **AI Slop** (blue-purple gradients, neon glassmorphism, card-in-card nesting, duplicate controls, dead-end drawers).
2. **Lipstick on a Bad Skeleton** (blindly beautifying a low-quality AI-generated 3-column layout that breaks at 1,000+ records).
3. **Austere Utility Skins on Commercial Products** (making public-facing consumer/creator SaaS look like a plain internal admin tool instead of **first-glance stunning + effortless to use**).
4. **Green-Build, Broken-Feel Handoffs** (passing `lint`/`build` while silently falling back to system fonts, double borders, hard-jumping sidebars, or swallowed click handlers).

## Core Workflow

1. **Step -1 — Codebase Discovery & Multi-Role Live Browser Capture (Optional Pre-Flight)** (`references/live-browser-capture.md`)
   - **Read-only route & role discovery**: Scans routes, portals/roles (e.g. standard user, admin, third-party staff workbench), and UI states from the codebase first so nothing hidden behind auth or secondary portals is missed.
   - **Permission-gated test setup**: Explicitly confirms a non-production/test environment and requests user permission before initializing per-role test accounts, seeding sample data, or topping up test quota/credits needed to capture gated screens.
   - **Tool-agnostic capture + JS telemetry**: Works with `ego-browser`, Playwright MCP, Chrome DevTools MCP, or Puppeteer at a locked `1440×900` (`dpr=1`) viewport (gracefully falling back to user-uploaded screenshots when unavailable), capturing every role's routes & key UI states while running a lightweight JS probe (`document.fonts`, computed `fontFamily`, horizontal overflow, duplicate buttons, native `<select>` audit).
2. **Step 0 — Product Interrogation & Scale Audit** (`references/product-interrogation.md`)
   - Scans existing screenshots for 5 legacy IA red flags and asks only about **user intent, high-frequency workflow, and data scale**—never outsources UI design choices to the user.
3. **Step 1 — Annotated Original Screenshots & Defect Diagnosis (Mandatory)**
   - Overlays numbered callouts on the captured/uploaded screenshots with First-Principles critique backed by telemetry data.
4. **Step 2 — 5 Zero-Reference 9/10 Craft Archetypes & Role-Aware Tiering** (`references/master-archetypes.md`)
   - Selects from 5 proven archetypes (*Precision Workbench*, *Editorial Studio*, *Analytical Clarity*, *Editorial Showcase*, and **Commercial Visual Studio** with rich media feature tiles, integrated photography/video previews, and conversion architecture).
   - Supports **Role-Aware Aesthetic Tiering** across full-stack apps (e.g. Commercial Visual Studio for Creator/Customer Portal, Analytical Clarity for Partner Workbench, Precision Workbench for Admin Console).
5. **Step 3 — Full-Detail Interactive HTML Prototype** (`references/anti-slop-floor.md`, `references/craft-and-states.md`)
   - Preserves all real business workflows and details (never shrinks a complex app into a toy skeleton) while enforcing a 4-level surface ladder, dual-layer shadows, concentric corners, single-toggle sidebar discipline, and full-page reading flows.
6. **Step 4 — Automated Slop Audit + Interaction Gate + Rendered Visual Self-Critique** (`scripts/slop_audit.py`)
   - Runs `python3 scripts/slop_audit.py <prototype.html>` before handoff.
7. **Step 5 — Copy-Pasteable Local AI Refactor Instructions + Post-Refactor Visual Verification Gate**
   - Generates structured implementation prompts for Claude Code, Cursor, Codex, etc., bundled with a mandatory post-refactor multi-role browser screenshot + render telemetry check.

## Repository Structure

```text
frontend-redesign-architect/
├── SKILL.md                             # Main skill instructions & end-to-end workflow
├── references/
│   ├── live-browser-capture.md          # Codebase route/role discovery, multi-role live capture, JS probe & post-refactor visual gate
│   ├── product-interrogation.md         # Step 0 intent discovery & interaction logic gate
│   ├── master-archetypes.md             # 5 zero-reference 9/10 archetypes (incl. Commercial Visual Studio & role-aware tiering)
│   ├── anti-slop-floor.md               # Hard engineering floor & physical light/geometry rules
│   └── craft-and-states.md              # Motion physics, states, and React Bits handoff rules
├── scripts/
│   └── slop_audit.py                    # Static anti-AI-slop HTML auditor
├── README.md                            # English documentation
├── README.zh-CN.md                      # Simplified Chinese documentation
└── LICENSE
```

## Quick Start

### Install for Local Coding Agents (Claude Code / Cursor / Codex / Gemini)
```bash
git clone https://github.com/hengruiYchuan/frontend-redesign-architect.git ~/.claude/skills/frontend-redesign-architect
```
Or clone into your workspace's `.skills/` / `.agents/skills/` folder and invoke `frontend-redesign-architect`.

### Run the Static Slop Auditor
```bash
python3 scripts/slop_audit.py path/to/prototype.html
```

## License

MIT
