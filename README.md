# frontend-redesign-architect

English | [简体中文](./README.zh-CN.md)

An AI Agent Skill that leads an end-to-end **frontend UI/UX redesign workflow** from live full-stack web apps or existing screenshots—**without needing reference images** and **without directly touching local source code**.

Built to eliminate three common AI frontend failure modes:
1. **AI Slop** (blue-purple gradients, neon glassmorphism, card-in-card nesting, duplicate controls, dead-end drawers).
2. **Lipstick on a Bad Skeleton** (blindly beautifying a low-quality AI-generated 3-column layout that breaks at 1,000+ records).
3. **Green-Build, Broken-Feel Handoffs** (passing `lint`/`build` while silently falling back to system fonts, double borders, hard-jumping sidebars, or swallowed click handlers).

## Core Workflow

1. **Step -1 — Codebase Discovery & Multi-Role Live Browser Capture (Optional Pre-Flight)** (`references/live-browser-capture.md`)
   - **Read-only route & role discovery**: Scans routes, portals/roles (e.g. standard user, admin, third-party staff workbench), and UI states from the codebase first so nothing hidden behind auth or secondary portals is missed.
   - **Permission-gated test setup**: Explicitly confirms a non-production/test environment and requests user permission before initializing per-role test accounts, seeding sample data, or topping up test quota/credits needed to capture gated screens.
   - **Tool-agnostic capture + JS telemetry**: Works with `ego-browser`, Playwright MCP, Chrome DevTools MCP, or Puppeteer at a locked `1440×900` (`dpr=1`) viewport (gracefully falling back to user-uploaded screenshots when unavailable), capturing every role's routes & key UI states while running a lightweight JS probe (`document.fonts`, computed `fontFamily`, horizontal overflow, duplicate buttons, native `<select>` audit).
2. **Step 0 — Product Interrogation & Scale Audit** (`references/product-interrogation.md`)
   - Scans existing screenshots for 5 legacy IA red flags (uncollapsible chrome, cross-page duplication, 1,000+ scale collapse, duplicate buttons, broken reading flows).
   - Asks only about **user intent, high-frequency workflow, and data scale**—never outsources UI design choices to the user.
3. **Step 1 — Annotated Original Screenshots & Defect Diagnosis**
   - Overlays numbered callouts on the captured/uploaded screenshots with First-Principles ("Why does this component exist?") critique backed by telemetry data.
4. **Step 2 — Zero-Reference 9/10 Craft Archetypes & New Layout Wireframes** (`references/master-archetypes.md`)
   - Selects from 4 proven software craft archetypes (*Precision Workbench*, *Editorial Studio*, *Analytical Clarity*, *Editorial Showcase*) and outputs redesigned layout schematics.
5. **Step 3 — Bespoke Product UI System & Interactive HTML Prototype** (`references/anti-slop-floor.md`, `references/craft-and-states.md`)
   - Enforces a 4-level surface ladder, dual-layer contact+ambient shadows, concentric corner geometry, single-accent discipline, strictly mutually-exclusive controls, and full-page reading flows with stateful breadcrumbs.
6. **Step 4 — Automated Slop Audit + Interaction Gate + Rendered Visual Self-Critique** (`scripts/slop_audit.py`)
   - Runs `python3 scripts/slop_audit.py <prototype.html>` before handoff.
7. **Step 5 — Copy-Pasteable Local AI Refactor Instructions + Post-Refactor Visual Verification Gate**
   - Generates structured, boundary-safe implementation prompts for Claude Code, Cursor, Codex, etc., bundled with a mandatory post-refactor multi-role browser screenshot + render telemetry check.

## Repository Structure

```text
frontend-redesign-architect/
├── SKILL.md                             # Main skill instructions & end-to-end workflow
├── references/
│   ├── live-browser-capture.md          # Codebase route/role discovery, multi-role live capture, JS probe & post-refactor visual gate
│   ├── product-interrogation.md         # Step 0 intent discovery & interaction logic gate
│   ├── master-archetypes.md             # Zero-reference 9/10 craft archetypes
│   ├── anti-slop-floor.md               # Hard engineering floor & physical light/geometry rules
│   └── craft-and-states.md              # Motion physics, states, and React Bits handoff rules
├── scripts/
│   └── slop_audit.py                    # Static anti-AI-slop HTML auditor
├── README.md                            # English documentation
├── README.zh-CN.md                      # Simplified Chinese documentation
└── LICENSE
```

## Quick Start

### Use with Claude Code / Cursor / Gemini / Agent Skills
Copy the repository folder into your agent's skills directory (e.g., `~/.claude/skills/frontend-redesign-architect` or your workspace `.skills/` folder), or import `SKILL.md` directly.

### Run the Static Slop Auditor
```bash
python3 scripts/slop_audit.py path/to/prototype.html
```

## License

MIT
