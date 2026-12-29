# High-Aesthetic Dashboard Craft & 15 Expressive Archetypes

This module defines the visual engineering, anti-slop guardrails, and **15 equal-weight Expressive Dashboard Archetypes** (Track A) alongside the **High-Density Precision Workbench** (Track B) so AI agents never fall into "example gravity" and default blindly to glassmorphism or generic Tailwind card grids.

---

## 0. Mandatory Creative Autonomy & Anti-Default-Glass Routing Gate

**TOP-LEVEL CREATIVE PRINCIPLE — `A00` FIRST-PRINCIPLES PRIORITY + 70/30 FUSION:**
The 15 archetypes (`A01–A15`) below are an **open-ended inspiration coordinate system and material gene pool**, NEVER a closed preset menu. Lock the structural craft laws (asymmetric hierarchy, 3:1 typographic scale jump, bespoke data primitives, 60-30-10 color restraint, `>= 4.5:1` contrast), while keeping surface aesthetics open to genuine invention:

1. **`A00` — First-Principles Bespoke Design (Highest Priority):** Whenever the product has a distinctive real-world physical metaphor or domain soul (e.g., coffee roasting curves, vinyl synthesizer, archival manuscript restoration, medical genomics, astronomical observatory), **derive bespoke material physics, palette, typography, and data primitives directly from the domain's real-world objects**. Do NOT force it into `A01–A15`.
2. **70/30 Archetype Fusion (Cross-Breeding):** When no single archetype captures the product's exact tension, blend **70% Primary Material Base + 30% Secondary Structural/Accent Tension** (e.g., `70% A03 Warm Paper` + `30% A02 Tactile Industrial dot-matrix`, or `70% A11 Obsidian Specular` + `30% A06 Swiss 0px Grid`). Cap at 2 genes maximum so the visual language stays disciplined.
3. **Fallback Reference Anchors (`A01–A15`):** Use the 15 equal-weight archetypes when the user wants rapid aesthetic alignment, cites a vibe, or needs protection against regressing into generic gray/blue SaaS cards or default glassmorphism.

**HARD RULE — NO DEFAULT GLASSMORPHISM:**
LLMs suffer from example gravity: if glassmorphism is the most detailed example, the model applies frosted glass to every product. Before writing a single line of CSS or layout code, you MUST run this 3-factor routing check and explicitly declare your visual direction (`A00` Bespoke, a `70/30` Fusion, or a single `A01–A15` Archetype, plus why it beats the alternatives):

1. **Product Domain & Emotional Tone** (Consumer ambient vs. Hardware/Creator vs. Editorial/Finance vs. Developer/Ops vs. Deep Reading/Knowledge)
2. **Daily Dwell Time** (Glanceable `< 10 min/day` allows bolder texture/contrast; Long-session `> 2 hr/day` requires low-glare surfaces and high reading comfort)
3. **Information Density** (Executive/Personal KPIs `< 12` signals → Track A Expressive Archetypes `A01–A15`; Operational CRUD/tables `> 20` concurrent signals → Track B Precision Workbench)

**Explicit Glassmorphism Prohibition Zones:**
- NEVER pick `A01 Ambient Glass` as the default for developer tools, log/telemetry consoles, serious accounting/financial ledgers, or long-session text/knowledge workbenches.
- Only select `A01 Ambient Glass` when the product explicitly benefits from ambient environmental mood (smart home, personal wellness, weather, consumer hardware companion) OR the user explicitly requests glassmorphism.

---

## 1. Track A vs. Track B Decision Matrix

| Dimension | Track A: Expressive Dashboard (`A01–A15`) | Track B: High-Density Precision Workbench |
| :--- | :--- | :--- |
| **Best For** | Personal/consumer dashboards, executive overviews, AI studios, creative tools, hardware companions, portfolio/brand analytics | SaaS admin consoles, trading/ops terminals, CRM/ERP, data pipelines, observability/log tables |
| **Grid System** | Asymmetric Bento (`4×3` or `12-col` with `1` hero `2×2` anchor + `2×1` + `1×1` cards) or Editorial Column Grid | Dense modular split panes, collapsible sidebars, pinned filter bars, virtualized tables |
| **Visual Anchors** | Bespoke non-chart data primitives (dot-matrix LEDs, sonar rings, pill timelines, topographic contours, analog dials) | Scannable tabular numerals (`tabular-nums`), compact sparklines, semantic status pills, keyboard-first command palette |
| **Whitespace Ratio** | `28%–45%` deliberate breathing room | `12%–22%` structured tight rhythm (`4px/8px` scale) |
| **Border & Surface** | Governed strictly by the selected Archetype (`A01–A15`) | Crisp `1px` neutral hairline (`rgba(0,0,0,0.08)` light / `rgba(255,255,255,0.08)` dark), flat elevation |

---

## 2. The 15 Equal-Weight Expressive Dashboard Archetypes (Track A)

Every archetype below carries equal token specificity. Pick **ONE** primary archetype per dashboard—never mash 3+ conflicting material languages into the same screen.

### Family I: Material & Tactile (物理材质与触感 — `A01–A05`)

#### `A01` — Ambient Glass Bento (弥散毛玻璃)
- **Surface & Background:** Multi-stop OKLCH warm/cool diffuse radial mesh canvas (`oklch(94% 0.04 55)` + soft coral/apricot/mint blobs); cards use translucent `rgba(255,255,255,0.46)` with `backdrop-filter: blur(20px) saturate(135%)`.
- **Border & Radius:** `1px solid rgba(255,255,255,0.62)` hairline stroke (no heavy muddy drop shadows); `28px–30px` outer radius.
- **Typography:** Clean humanist/geometric sans (`Plus Jakarta Sans` / `Inter`), `tabular-nums`, light-to-medium weight display numerals.
- **Signature Viz Primitive:** Dot-matrix LED hero tile, concentric radial sonar pulse, translucent pill timeline.
- **Best For:** Smart home, plant/pet/environmental monitors, consumer IoT, wellness companions.
- **Guardrails & Anti-Pattern:** Cap active `backdrop-filter` blur layers at `<= 6` visible cards to avoid GPU jank; ensure text contrast `>= 4.5:1` over bright mesh hotspots; include solid-fallback opacity for reduced-transparency settings.

#### `A02` — Tactile Industrial Hardware (工业触感硬件 · Teenage Engineering 风)
- **Surface & Background:** Matte molded ABS/polycarbonate light gray (`#EAECE8`) canvas; cards in `#F4F5F2` with recessed dark OLED wells (`#18191B`) and physical bevels (`inset 0 1px 0 #FFFFFF, 0 2px 4px rgba(0,0,0,0.06)`).
- **Border & Radius:** `1px solid #D2D5CE` crisp seam; `10px–14px` machined radius; tactile recessed button pits.
- **Typography:** Technical grotesque + crisp monospace (`JetBrains Mono` / `Space Mono`), uppercase `10px` micro-labels (`letter-spacing: 0.12em`).
- **Signature Viz Primitive:** High-contrast orange/white dot-matrix OLED readout, physical rotary knob/fader sliders, hardware toggle switches, safety-orange (`#FF4D00`) accent caps.
- **Best For:** AI agent control decks, audio/video creator tools, hardware companions, developer gadgets.
- **Anti-Pattern:** Never add blurry neon glows or squishy gradients—keep edges machined, matte, and physical.

#### `A03` — Warm Paper & Ink (暖纸张油墨 · 手账/出版物)
- **Surface & Background:** Warm oat/parchment base (`#F4EFE6`) with subtle SVG/CSS paper fiber grain; cards in `#FAF7F0` or pure unboxed sections separated by subtle tonal shifts.
- **Border & Radius:** `1px solid #DDD5C7` or `1px dashed #C8BEB0`; `4px–8px` gentle stationery corners.
- **Typography:** Editorial serif headings (`Newsreader` / `Georgia` / `Noto Serif SC`) paired with crisp ink-black (`#1C1917`) body and muted sepia (`#6B6358`) metadata; terracotta (`#C2593F`) or forest ink (`#2F5D50`) accents.
- **Signature Viz Primitive:** Hand-drawn-feel ink bar ticks, stamped status seals, margin-note callouts, calm calendar heatmaps.
- **Best For:** Knowledge bases, reading/writing trackers, personal finance journals, long-session reflection tools.
- **Anti-Pattern:** Never use pure `#000000` or pure `#FFFFFF`, and never use glowing neon status badges.

#### `A04` — Ceramic & Soft Clay (陶瓷软泥拟态 · 温润消费级)
- **Surface & Background:** Soft stoneware base (`#F3EFEA`); plump matte ceramic cards (`#FCF9F5`) using gentle directional inner highlights (`inset 0 2px 3px #FFFFFF, 0 8px 20px rgba(84,70,54,0.06)`).
- **Border & Radius:** `1px solid rgba(255,255,255,0.85)`; generous `24px–32px` pebble-smooth corners.
- **Typography:** Friendly rounded geometric sans (`Nunito` / `DM Sans`), soft charcoal text (`#2D2926`), sage (`#6B9080`) / clay peach (`#E08E6D`) / butter (`#E9C46A`) pastel accents.
- **Signature Viz Primitive:** Pill-shaped liquid progress capsules, soft stacked pebble rings, tactile rounded toggle pills.
- **Best For:** Health & sleep apps, habit builders, meditation/mood trackers, friendly AI companions.
- **Anti-Pattern:** Avoid muddy 2020-era double-shadow neumorphism with illegible low-contrast gray-on-gray text.

#### `A05` — Brushed Aluminum Instrument (拉丝金属仪盘 · Braun / Dieter Rams 风)
- **Surface & Background:** Anodized silver-gray (`#DFE3E6`) with ultra-fine directional metallic sheen; instrument modules in `#ECEFF1` with recessed dark-graphite gauge faces (`#222629`).
- **Border & Radius:** `1px solid #BFC6CC` precision seam + `inset 0 1px 0 rgba(255,255,255,0.7)`; `6px–8px` disciplined industrial corners.
- **Typography:** Neo-grotesque (`Helvetica Neue` / `Inter`), strictly aligned tabular numerals, Braun signal red (`#D9381E`) and emerald (`#1E8E5A`) LED pinpoints only.
- **Signature Viz Primitive:** Precision semicircular analog dials, calibrated tick-mark scales, physical detent steppers.
- **Best For:** Automotive/EV dashboards, energy & solar monitoring, laboratory/engineering instrumentation.
- **Anti-Pattern:** Zero decorative gradients or whimsical illustrations—every pixel must justify its functional role.

---

### Family II: Editorial & Graphic Tension (排版张力与平面构成 — `A06–A10`)

#### `A06` — Editorial Swiss Grid (瑞士社论网格)
- **Surface & Background:** Crisp gallery white (`#FFFFFF`) or bone (`#FAFAFA`); zero card drop shadows—entire layout is an exposed architectural grid.
- **Border & Radius:** `1px solid #18181B` or `#D4D4D8` full-bleed hairline rules dividing every cell; `0px` sharp corners.
- **Typography:** High-contrast typographic scale—monumental `48px–72px` display numerals (`Instrument Serif` / `Playfair Display` or tight grotesque) paired with `11px` tracked uppercase index tags; single razor-sharp accent (crimson `#E11D48` or cobalt `#1D4ED8`).
- **Signature Viz Primitive:** Proportional horizontal rule bars, stark typographic KPI ratios, crisp hairline sparklines with labeled endpoints.
- **Best For:** Research synthesis dashboards, wealth/portfolio summaries, luxury brand analytics, executive annual/monthly reports.
- **Anti-Pattern:** Never add rounded pill cards or soft gradients inside a Swiss grid—sharpness and alignment *are* the aesthetic.

#### `A07` — Neo-Brutalism (新粗野机能风)
- **Surface & Background:** Warm cream (`#FFFDF5`) or high-key off-white canvas; punchy color-blocked cards (`#FFFFFF`, `#FFE600`, `#A7F3D0`, `#C4B5FD`) with raw graphic confidence.
- **Border & Radius:** `2px–2.5px solid #111111` hard ink outlines; `4px 4px 0 #111111` zero-blur hard offset shadows; `4px–6px` stubby corners.
- **Typography:** Bold grotesque (`Space Grotesk` / `Syne`) + bold monospace numerals; high-contrast black `#111111` text everywhere.
- **Signature Viz Primitive:** Chunky hatched/striped progress blocks, bold stamped pill badges, stepped pixel-sharp bar charts.
- **Best For:** Indie maker tools, creator monetization dashboards, hackathon/Web3 trackers, playful SaaS products.
- **Anti-Pattern:** Never mix soft blurred shadows with hard borders, and limit simultaneous loud fill colors to `<= 3` per viewport.

#### `A08` — Bauhaus Color-Block (包豪斯几何色块)
- **Surface & Background:** Warm architectural off-white (`#F5F2EB`) with bold primary color tiles (cobalt `#1D4ED8`, cadmium yellow `#EAB308`, vermilion `#DC2626`, matte charcoal `#18181B`) acting directly as structural containers.
- **Border & Radius:** `2px solid #18181B` structural dividers; mix of `0px` blocks and pure geometric circles/half-circles (`9999px`).
- **Typography:** Geometric sans (`Futura` / `Outfit` / `DM Sans`) in heavy and light contrast; bold oversized numbers anchored to corners.
- **Signature Viz Primitive:** Pure geometric circle/arc proportion diagrams, primary-color modular block timelines, strict Bauhaus grid calendars.
- **Best For:** Design/creative agency dashboards, project milestone boards, education/studio KPIs.
- **Anti-Pattern:** Never muddy the primary palette with pastel gradients or timid borders.

#### `A09` — Japanese Zen Minimal (日式极简侘寂 · Muji 风)
- **Surface & Background:** Ultra-calm linen white (`#F7F6F2`) with `>= 42%` intentional negative space; cards barely lift from canvas (`#FCFBFA`).
- **Border & Radius:** Hairline `1px solid #E5E2DA`; `2px–4px` quiet corners; zero shadows.
- **Typography:** Thin-to-regular refined sans (`Inter` / `Noto Sans SC`) with generous line-height (`1.7`); deep sumi ink (`#2A2927`), ash secondary (`#8C8982`), single indigo (`#3B526B`) or moss (`#5C7457`) whisper accent.
- **Signature Viz Primitive:** Ultra-thin `2px` hairline progress rules, sparse dot-plot calendars, whisper-quiet single-metric focus blocks.
- **Best For:** Personal minimalism trackers, calm finance/budgeting, journaling/habit reflection, focus timers.
- **Anti-Pattern:** Never crowd more than 6 data points on screen or use bold attention-grabbing badges.

#### `A10` — Broadsheet Financial Print (金融报刊大屏 · FT / Bloomberg Print 风)
- **Surface & Background:** Signature warm newsprint/salmon tint (`#FFF1E5`) canvas; crisp cream/white inset data tables (`#FFF9F4`) with classic double-rule section headers.
- **Border & Radius:** `1px solid #D9C3B0` column rules + `2px solid #1F1A17` top masthead rule; `0px–2px` corners.
- **Typography:** Authoritative editorial serif (`Georgia` / `Times` / `Noto Serif SC`) for headlines and big figures + condensed sans/mono for tickers; classic FT teal (`#0D7680`) and claret (`#990F3D`) for positive/negative deltas.
- **Signature Viz Primitive:** Newspaper-style ranked leaderboards, dual-tone delta bars, multi-column annotated sparkline strips.
- **Best For:** Investment research, macro/market dashboards, media/news intelligence, executive briefings.
- **Anti-Pattern:** Never use neon green/red crypto-casino colors on a broadsheet surface.

---

### Family III: Dark, Luminous & Futuristic (暗夜光影与数字先锋 — `A11–A15`)

#### `A11` — Obsidian Specular Rim (黑曜石金属高光 · Linear / Raycast 进阶风)
- **Surface & Background:** Layered obsidian depths (`#09090B` canvas → `#111114` surface → `#18181C` elevated); zero muddy gray wash.
- **Border & Radius:** `1px solid rgba(255,255,255,0.08)` perimeter with a crisp **top 1px specular gradient rim** (`linear-gradient(90deg, transparent, rgba(255,255,255,0.28), transparent)`) simulating overhead studio light on anodized metal; `12px–16px` radius.
- **Typography:** Crisp `Inter` + `JetBrains Mono` tabular figures; `#F4F4F5` primary, `#71717A` muted, restrained electric indigo (`#818CF8`) or ice cyan (`#38BDF8`) accent.
- **Signature Viz Primitive:** Razor-sharp glowing line peaks with subtle vertical gradient fade, sleek command-bar status strips, precision micro-bars.
- **Best For:** Developer platforms, modern AI/SaaS dark dashboards, high-frequency productivity consoles.
- **Anti-Pattern:** Never turn the background into a rainbow gradient soup—keep illumination surgical and restrained.

#### `A12` — Retro Phosphor HUD (复古荧光终端 · CRT / 示波器风)
- **Surface & Background:** Deep phosphor black (`#060D08`) with ultra-subtle `1px` horizontal CRT scanline overlay (`rgba(57,255,20,0.03)`) and `#0A160E` terminal modules.
- **Border & Radius:** `1px solid rgba(57,255,20,0.32)` with corner crosshair brackets (`+`); `0px–2px` sharp terminal edges.
- **Typography:** Pure monospace (`JetBrains Mono` / `Fira Code`), phosphor green (`#39FF14`) or amber (`#FFB000`) primary readouts with subtle text-shadow bloom (`0 0 8px rgba(57,255,20,0.35)`).
- **Signature Viz Primitive:** ASCII/block-character progress meters (`[████████░░]`), oscilloscope sine/step waveforms, live scrolling log tickers.
- **Best For:** Server/infra monitoring, quantitative trading bots, hacker/geek tools, retro-themed system monitors.
- **Anti-Pattern:** Keep scanlines below 5% opacity so readability never suffers.

#### `A13` — Aerospace Telemetry HUD (太空任务控制 · SpaceX / NASA 风)
- **Surface & Background:** Deep orbital navy-black (`#050A14`) with faint technical coordinate grid (`rgba(56,189,248,0.06)`); crisp translucent-free tactical panels (`#0A1324`).
- **Border & Radius:** `1px solid rgba(56,189,248,0.22)` with chamfered/technical corner accents; `4px` precision radius.
- **Typography:** Condensed technical sans + tabular monospace (`JetBrains Mono`); pure white `#F8FAFC` numerals, telemetry cyan (`#38BDF8`), caution amber (`#F59E0B`), nominal emerald (`#10B981`).
- **Signature Viz Primitive:** Concentric orbital/azimuth rings, segmented thruster/load gauges, multi-channel live telemetry timelines.
- **Best For:** AI agent orchestration hubs, real-time streaming ops, robotics/drone/vehicle telemetry, mission-critical NOCs.
- **Anti-Pattern:** Avoid sci-fi movie clutter (fake spinning rings with no data)—every reticle and tick must bind to a real metric.

#### `A14` — Darkroom Cine LUT (暗房胶片摄影 · Leica / DaVinci 风)
- **Surface & Background:** Warm cinema charcoal (`#121110`) canvas with `#1B1917` matte modules inspired by color-grading suites and Leica rangefinders.
- **Border & Radius:** `1px solid #2E2B28`; `6px` machined corners; subtle film-perforation or ruler tick accents.
- **Typography:** Refined grotesque + camera-lens monospace (`f/1.4`, `ISO 400` rhythm); warm parchment white (`#F5F0EB`) text, darkroom safelight red (`#E53935`) and warm tungsten (`#D99B52`) accents.
- **Signature Viz Primitive:** Exposure-compensation ruler sliders, RGB/luminance histogram curves, frame-counter strip timelines.
- **Best For:** Video/audio production pipelines, media/DAM studios, photography & creator analytics.
- **Anti-Pattern:** Never use cold blue-tinted grays—keep all neutrals subtly warm.

#### `A15` — Ambient Data Art / Topographic (数据即画布 · 生成艺术风)
- **Surface & Background:** Deep abyssal slate (`#07111C`) where container borders nearly vanish and the **data visualization itself** (topographic contour lines, fluid density fields, or luminous dot-matrix heatmaps) fills the viewport as living art.
- **Border & Radius:** Minimalist floating hairline hair-rules (`1px solid rgba(255,255,255,0.10)`) or borderless overlays; `16px–20px` soft HUD pills for controls only.
- **Typography:** Ultra-clean geometric sans + crisp tabular numbers floating directly over negative space of the visual field; bioluminescent teal (`#2DD4BF`), coral (`#FB7185`), and soft gold (`#FBBF24`) data encoding.
- **Signature Viz Primitive:** Layered SVG topographic contour maps, organic dot-density constellations, fluid area ridges.
- **Best For:** Climate/energy/geo displays, AI compute cluster visualizations, lobby/executive display screens, storytelling data apps.
- **Anti-Pattern:** Always keep a clear contrast halo or dark scrim behind floating numbers so art never obscures legibility.

---

## 3. Asymmetric Bento & Bespoke Data Viz Rules (Cross-Archetype)

Regardless of which of the 15 archetypes you select, follow these structural craft rules:
1. **Break Uniform Card Grids:** Avoid 4 identical KPI boxes in a row. Pair **1 Dominant Hero Anchor** (occupying `2×2` or `50%` width) with asymmetric secondary modules (`2×1` timeline/trend + `1×1` status/action tiles).
2. **Replace Generic Charts with Bespoke Primitives:** Before reaching for a default Chart.js bar/pie chart, check if a bespoke primitive communicates faster: dot-matrix LED displays, concentric sonar/radar pulses, pill timelines, exposure rulers, hatched brutalist bars, or topographic contours.
3. **Tabular Numerals Everywhere:** Always apply `font-variant-numeric: tabular-nums` on live metrics, counters, timestamps, and deltas so numbers never jitter during updates.
4. **Live Token Discipline:** Every dashboard must expose a cohesive token system (`--bg`, `--surface`, `--border`, `--radius`, `--ink`, `--accent`) with verified `>= 4.5:1` body text contrast.
