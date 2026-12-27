# frontend-redesign-architect

An AI Agent Skill that leads an end-to-end **frontend UI/UX redesign workflow** from existing webpage screenshots—**without needing reference images** and **without directly touching local source code**.

Built to eliminate two common AI frontend failure modes:
1. **AI Slop** (blue-purple gradients, neon glassmorphism, card-in-card nesting, duplicate controls, dead-end drawers).
2. **Lipstick on a Bad Skeleton** (blindly beautifying a low-quality AI-generated 3-column layout that breaks at 1,000+ records).

## Core Workflow

1. **Step 0 — Product Interrogation & Scale Audit** (`references/product-interrogation.md`)
   - Scans existing screenshots for 5 legacy IA red flags (uncollapsible chrome, cross-page duplication, 1,000+ scale collapse, duplicate buttons, broken reading flows).
   - Asks only about **user intent, high-frequency workflow, and data scale**—never outsources UI design choices to the user.
2. **Step 1 — Annotated Original Screenshots & Defect Diagnosis**
   - Overlays numbered callouts on the original screenshots with First-Principles ("Why does this component exist?") critique.
3. **Step 2 — Zero-Reference 9/10 Craft Archetypes & New Layout Wireframes** (`references/master-archetypes.md`)
   - Selects from 4 proven software craft archetypes (*Precision Workbench*, *Editorial Studio*, *Analytical Clarity*, *Editorial Showcase*) and outputs redesigned layout schematics.
4. **Step 3 — Bespoke Product UI System & Interactive HTML Prototype** (`references/anti-slop-floor.md`, `references/craft-and-states.md`)
   - Enforces a 4-level surface ladder, dual-layer contact+ambient shadows, concentric corner geometry, single-accent discipline, strictly mutually-exclusive controls, and full-page reading flows with stateful breadcrumbs.
5. **Step 4 — Automated Slop Audit + Interaction Gate + Rendered Visual Self-Critique** (`scripts/slop_audit.py`)
   - Runs `python3 scripts/slop_audit.py <prototype.html>` before handoff.
6. **Step 5 — Copy-Pasteable Local Coding AI Refactor Instructions**
   - Generates structured, boundary-safe implementation prompts (with optional restrained React Bits `shadcn` picks) for Claude Code, Cursor, Codex, etc.

## Repository Structure

```text
frontend-redesign-architect/
├── SKILL.md                             # Main skill instructions & workflow
├── references/
│   ├── product-interrogation.md         # Step 0 intent discovery & interaction logic gate
│   ├── master-archetypes.md             # Zero-reference 9/10 craft archetypes
│   ├── anti-slop-floor.md               # Hard engineering floor & physical light/geometry rules
│   └── craft-and-states.md              # Motion physics, states, and React Bits handoff rules
├── scripts/
│   └── slop_audit.py                    # Static anti-AI-slop HTML auditor
├── README.md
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
