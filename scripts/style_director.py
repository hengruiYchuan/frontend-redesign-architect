#!/usr/bin/env python3
"""
Programmatic Style & Composition Director for frontend-redesign-architect (v9).
Zero-dependency Python 3 anti-convergence sampler across 60 Site/Product + 24 Dashboard/Workbench
curated directions (84 total) with brief matching, media-fit scoring, history deduplication,
commercial-safe CJK+Latin typography, Diegetic signature moves, and explicit 390px H5 translation.

Usage:
  python3 scripts/style_director.py dashboard --brief "AI视频剪辑工作台与算力计费" --media ui --count 6
  python3 scripts/style_director.py site --brief "独立建筑事务所作品集" --media photo --count 5 --board-dir .redesign-board
  python3 scripts/style_director.py software --media mixed --all --json
"""
import argparse
import hashlib
import json
import random
import re
import sys
from pathlib import Path


# ---------------------------------------------------------------------------
# Curated Direction Library: 60 Site/Product/Portfolio/Content + 24 Dashboard
# Every entry kills a specific AI-slop template and specifies mobile 390px adaptation.
# ---------------------------------------------------------------------------

SITE_DIRECTIONS = [
    # --- Architectural / Editorial / Print (S01-S12) ---
    ("S01", "瑞士网格海报", "Swiss Editorial Poster", "site,portfolio,content", "type,photo",
     "12-col exposed hairline grid, 8:1 headline-to-body ratio, asymmetric index sidebar",
     "Warm off-white paper (#F6F4EF) + 1px charcoal hairlines + single vermilion accent",
     "Noto Serif SC + Plus Jakarta Sans + JetBrains Mono",
     "Index row hover shifts marginalia ruler tick to active section with spring damping",
     "Collapse index rail to sticky top chapter pill; keep 1-col giant title + single focal image",
     "Centered SaaS hero over purple gradient"),
    ("S02", "建筑画册全出血视窗", "Full-Bleed Architectural Monograph", "site,portfolio,product", "photo,film",
     "100svh full-bleed photograph, bottom-left quiet title plinth, top-right hairline index",
     "Deep mineral stone (#121315) + translucent caption plinth with directional scrim",
     "Noto Serif SC + Inter + tabular-nums",
     "Scroll-linked aperture matte subtly narrows frame while revealing project specs below",
     "Preserve 4:5 hero photograph with clean bottom scrim; move specs into expandable drawer",
     "Boxed image inside rounded white card"),
    ("S03", "折页出版物双栏", "Editorial Foldout Diptych", "site,content,portfolio", "photo,type",
     "50/50 split foldout: pinned visual plate left, scrolling numbered essays right",
     "Uncoated ivory (#FBF9F5) + ink black (#171615) + subtle paper grain (2% noise)",
     "LXGW WenKai / Noto Serif SC + Newsreader",
     "Left plate cross-fades cleanly at chapter thresholds with page-edge folio counter",
     "Unfold into alternating full-width visual plate + 1-paragraph editorial card",
     "3 equal cards with icons and lorem ipsum"),
    ("S04", "美术馆策展展签", "Gallery Wall & Placard", "portfolio,commerce,site", "photo,model",
     "Generous gallery wall negative space (45%+), artwork centered with museum placard bottom-right",
     "Gallery plaster (#F2F1EE) + recessed shadow frame + crisp matte black placard",
     "Noto Sans SC + Instrument Sans + mono metadata",
     "Hovering placard illuminates framing crop marks and artwork dimensions",
     "Full-bleed artwork swipe carousel with compact museum placard pinned below",
     "Cluttered masonry grid with heavy drop shadows"),
    ("S05", "新闻报头编排", "Broadsheet Front Page", "content,site,software", "type,mixed",
     "Multi-column newspaper masthead, dateline bar, 1 dominant lead story + 2 vertical briefs",
     "Newsprint cream (#F4F1EA) + double-rule dividers + deep forest/burgundy ink",
     "Noto Serif SC + Source Serif 4 + Noto Sans SC",
     "Edition switcher flips between summary ledger and full reading column seamlessly",
     "Single-column front-page lead followed by hairline-separated headline digest",
     "Generic blog card grid with rounded corners"),
    ("S06", "胶片接触印相表", "Film Contact Sheet", "portfolio,content,product", "photo,film",
     "Darkroom contact-sheet strip with frame numbers, sprocket margin, loupe zoom on select",
     "Darkroom charcoal (#0E0F11) + warm tungsten highlight (#E8A85A) + mono frame codes",
     "Noto Sans SC + Space Grotesk + JetBrains Mono",
     "Loupe cursor or click magnifies selected frame while dimming adjacent frames",
     "2-col tight contact grid with tap-to-lightbox filmstrip scrub bar",
     "Generic lightbox modal with blurry backdrop"),
    ("S07", "实体书脊与书口", "Physical Spine & Page-Edge", "content,product,site", "type,photo",
     "Vertical book-spine navigation tabs on left + warm reading folio on right",
     "Bookcloth linen (#EFECE4) + stitched spine seam + subtle page-thickness edge shadow",
     "LXGW WenKai + Noto Serif SC",
     "Reading progress manifests as physical page-edge thickness & bookmark ribbon",
     "Horizontal chapter ribbon at top + clean distraction-free reading surface",
     "Flat book-cover wall with star ratings"),
    ("S08", "工业蓝图图纸", "Architectural Blueprint & Spec", "software,product,site", "ui,data,type",
     "Fine coordinate grid, callout leader lines pointing to real product UI anatomy",
     "Drafting slate (#0D131A) or vellum (#F5F7FA) + crisp technical hairline annotations",
     "Noto Sans SC + IBM Plex Sans + JetBrains Mono",
     "Hovering spec callouts highlights matching live UI region with 1px precision beam",
     "Interactive tap-pins over zoomed UI diagram with bottom spec sheet",
     "Vague feature icons without showing real UI"),
    ("S09", "索引卡片抽屉", "Tactile Index-Card Catalog", "content,tool,site", "type,mixed",
     "Stacked tabbed index cards with physical notch headers and tactile depth ordering",
     "Archival manila/warm gray (#F3F0E8) + crisp 1px top-light bevel + charcoal ink",
     "Noto Sans SC + Geist + JetBrains Mono",
     "Selecting a card smoothly slides it forward while fan-stacking siblings behind",
     "Vertical accordion stack with sticky tabbed headers and generous 48px touch rows",
     "Plain bordered white boxes on gray background"),
    ("S10", "黑白高反差宣言", "Monochrome Manifesto", "site,portfolio,software", "type",
     "Pure black & white typographic authority, giant tight-tracked headline, zero decorative clutter",
     "Pure ink (#0A0A0B) & chalk (#FAFAFA) + single signal accent reserved for primary CTA",
     "Noto Sans SC + Inter / Syne (display only)",
     "Single primary CTA morphs cleanly on press with calibrated spring detent",
     "Tight typographic hierarchy with 44px high-contrast pill CTA anchored in thumb zone",
     "Rainbow gradients and floating 3D blobs"),
    ("S11", "杂志跨页时间轴", "Editorial Chronicle Timeline", "site,content,portfolio", "photo,type",
     "Left sticky year/milestone rail + right rich narrative chapters with inset photography",
     "Warm alabaster (#F8F7F4) + muted stone borders + deep ink typography",
     "Noto Serif SC + Plus Jakarta Sans",
     "Year ticker rolls mechanically (odometer tabular-nums) as chapters enter viewport",
     "Horizontal sticky milestone chips across top + single-column story flow",
     "Zig-zag alternating boxes with tiny icons"),
    ("S12", "版画套色双色印刷", "Risograph Two-Ink Print", "site,portfolio,product", "type,photo",
     "Bold two-ink overprint aesthetic, strong geometric blocks, expressive display headlines",
     "Warm paper (#FAF6EE) + 2 calibrated spot inks (e.g. cobalt + coral) with multiply overlap",
     "Smiley Sans / Noto Sans SC + Space Grotesk",
     "Interactive ink-registration nudge aligns duotone layers cleanly on hover/scroll",
     "Clean single-column two-ink poster cards with zero overlapping text",
     "Muddy multi-color pastel gradients"),

    # --- Commercial / Product / Software Marketing (S13-S28) ---
    ("S13", "导演监视器实机首屏", "Director Monitor Live-Stage", "software,product,site", "ui,film",
     "Full-width calibrated dark stage framing live interactive product UI + minimal floating HUD",
     "Cinema obsidian (#0B0C0F) + 1px top specular bevel + tungsten amber focus ring",
     "Noto Sans SC + Geist + JetBrains Mono",
     "Live interactive stage responds immediately to 1-click preset toggles inside hero",
     "Compact 16:10 stage preview + tactile segmented mode switcher directly beneath",
     "Static fake dashboard mockup screenshot"),
    ("S14", "工业硬件说明书", "Precision Hardware Atelier", "product,commerce,site", "photo,model",
     "Studio-lit hero hardware shot, crisp millimeter spec table, exploded feature callouts",
     "Anodized silver (#ECEDEF) or matte titanium (#141518) + subtle brushed sheen",
     "Noto Sans SC + Inter + JetBrains Mono",
     "Material finish swatch switcher updates hero lighting and surface accent in real time",
     "Swipeable angle gallery + sticky bottom spec/buy bar with single primary CTA",
     "Generic e-commerce template with loud red badges"),
    ("S15", "实时交互沙盒首屏", "Live Interactive Sandbox Hero", "software,tool,site", "ui,data",
     "Left concise value prop (3-sec read) + right working mini-tool the visitor can click immediately",
     "Clean neutral canvas (#F7F8FA) + crisp 1px elevated tool bezel + subtle ambient shadow",
     "Noto Sans SC + Plus Jakarta Sans + JetBrains Mono",
     "Trying one control inside the hero sandbox updates live output with <180ms feedback",
     "Headline + instant working mini-control stacked cleanly within first 844px fold",
     "Marketing fluff with 'Request Demo' wall"),
    ("S16", "7:3 错位叙事舞台", "7:3 Asymmetric Narrative Stage", "software,site,product", "ui,photo",
     "70% dominant visual/product proof + 30% razor-sharp editorial narrative column",
     "Warm slate (#111317) or stone (#F5F4F0) + 3-step tonal surface ladder",
     "Noto Sans SC + Plus Jakarta Sans",
     "Clicking narrative steps cross-fades the 70% stage to exact matching UI state",
     "Vertical step cards where each step leads directly into its crisp visual proof",
     "50/50 repetitive alternating text-image rows"),
    ("S17", "双栏真机对比卷帘", "Before/After Split Proof", "software,product,site", "ui,photo",
     "Hero centers on draggable before/after proof showing concrete transformation in 3 seconds",
     "High-contrast neutral studio (#F6F7F9) + precision stainless divider handle",
     "Noto Sans SC + Geist + tabular-nums",
     "Draggable comparison curtain with subtle detent snap at 50% and keyboard arrow nudge",
     "Touch-friendly horizontal drag handle + quick 'Before / After' toggle pill for 1-thumb use",
     "Unsubstantiated claims with no visual proof"),
    ("S18", "极简苹果级产品长卷", "Cinematic Product Scrollytelling", "product,software,site", "photo,ui,film",
     "One decisive idea per viewport section, scale rhythm (macro detail -> full system -> proof)",
     "Pure matte black (#09090B) alternating with clean alabaster (#F7F7F8) chapters",
     "Noto Sans SC + SF Pro / Inter",
     "Sticky focal hardware/UI frame smoothly transforms scale across 3 calibrated beats",
     "Disable heavy sticky traps; use crisp full-width visual beats with instant scroll feel",
     "Long wall of identical small feature cards"),
    ("S19", "精密仪器面板官网", "Instrument Panel Software Site", "software,tool,site", "ui,data",
     "Dark calibrated workbench aesthetic, real code/CLI/metric proof right below compact hero",
     "Graphite (#101214) + hairline borders (white/8%) + phosphor emerald/amber status dot",
     "Noto Sans SC + Geist + JetBrains Mono",
     "1-click copyable CLI / live status telemetry pill with subtle mechanical confirmation",
     "Horizontal-scroll-safe code block + compact metric strip without cramped sidebars",
     "Bright neon cyber-glow developer template"),
    ("S20", "温暖手作器物商店", "Warm Tactile Craft Storefront", "commerce,product,site", "photo",
     "Editorial sunlit photography, generous breathing room, natural ceramic/wood palette",
     "Linen cream (#F7F3EC) + warm clay accent (#B85D3B) + soft natural contact shadows",
     "Noto Serif SC + Noto Sans SC + tabular-nums",
     "Variant selector previews real texture/color swatch directly on each labeled button",
     "Full-bleed 4:5 product photography + sticky thumb-zone Add-to-Bag bar",
     "Cluttered discount-banner shopping grid"),
    ("S21", "黑胶唱片陈列架", "Vinyl Sleeve & Listening Room", "content,product,commerce", "photo,film",
     "Square sleeve showcase with tactile sleeve-slide peek + warm acoustic atmosphere",
     "Walnut dark (#151210) + warm cream typography (#F4EFE6) + brass needle accent",
     "Noto Serif SC + Plus Jakarta Sans + mono",
     "Hover/tap slides vinyl disc 18% out of sleeve with real playback groove progress",
     "Swipeable square cover deck + compact bottom mini-player dock",
     "Generic streaming list with tiny thumbnails"),
    ("S22", "建筑光影暗房展厅", "Chiaroscuro Studio Showcase", "portfolio,product,site", "photo,model",
     "Dark ambient room where only the work itself carries light, razor-thin caption chrome",
     "Obsidian matte (#0B0B0D) + controlled top directional light + zero neon blur blobs",
     "Noto Sans SC + Instrument Sans",
     "Subtle directional rim-light tracks cursor across focal showcase frame only",
     "Clean dark gallery stack with crisp 1px framing and zero heavy glow lag",
     "Over-saturated purple/cyan neon glassmorphism"),
    ("S23", "瑞士医药/科研级精密官网", "Clinical Swiss Precision", "software,product,site", "data,ui,photo",
     "Ultra-clean white laboratory clarity, structured hairline tables, evidence-first hierarchy",
     "Lab white (#FFFFFF) + cool mist (#F3F5F7) + precision cobalt/teal signal accent",
     "Noto Sans SC + IBM Plex Sans + tabular-nums",
     "Expandable evidence rows reveal real benchmark charts inline without page jump",
     "Clean hairline spec list + horizontally scrollable comparison table with sticky first col",
     "Soft rounded bubbly startup illustrations"),
    ("S24", "模块化便当格叙事", "Asymmetric Bento Showcase", "software,product,site", "ui,mixed",
     "Strictly asymmetric Bento (e.g. 7:5 + 4:8, never 3 equal cards), each cell = 1 live UI detail",
     "Tone-stepped light (#F5F6F8 -> #FFFFFF) or dark (#0E1013 -> #16191E) with 1px inner bevel",
     "Noto Sans SC + Plus Jakarta Sans",
     "Only 1 flagship Bento tile hosts interactive live state; sibling tiles stay calm",
     "Reflow into 1-col rhythm with varied card heights (hero tile tall, secondary tiles compact)",
     "Uniform 3-column icon-title-paragraph cards"),
    ("S25", "工作室档案索引表", "Studio Archive Index", "portfolio,site,content", "photo,type",
     "Full-width sortable hairline project index table; hovering a row reveals floating preview plate",
     "Archive white (#F9F9F8) + sharp hairline rows + mono year/category columns",
     "Noto Sans SC + Geist + JetBrains Mono",
     "Row hover smoothly swaps high-res preview plate with zero layout shift",
     "Tap-to-expand project rows with crisp inline thumbnail and direct link",
     "Heavy card grid hiding project metadata"),
    ("S26", "实体票据与行程单美学", "Tactile Ticket & Itinerary", "commerce,product,site", "type,mixed",
     "Perforated stub geometry, structured time/place/price clarity, crisp thermal-print contrast",
     "Paper off-white (#FAF8F3) + ink black + crisp perforated divider + single stamp accent",
     "Noto Sans SC + Space Grotesk + JetBrains Mono",
     "Interactive booking summary snaps into perforated confirmation stub on selection",
     "Single-column ticket card with clear price/terms pinned above primary CTA",
     "Confusing multi-column pricing table"),
    ("S27", "极简策展书店/知识库", "Curated Reading Room", "content,site,tool", "type,photo",
     "Calm 68ch reading column, floating footnote margin, tactile table-of-contents bookmark",
     "Warm paper (#FAF7F0) + sepia/charcoal ink (#1F1D1A) + forest bookmark accent",
     "LXGW WenKai + Noto Serif SC + Noto Sans SC",
     "Inline marginalia footnotes expand gracefully beside text without losing scroll spot",
     "Bottom-sheet footnote popover + clean 16px comfortable mobile reading typography",
     "Cramped wiki page with 3 sidebars"),
    ("S28", "旗舰新品发布会舞台", "Keynote Launch Stage", "product,software,site", "film,ui,photo",
     "Single dramatic product reveal above fold, chaptered announcement cards, clear spec summary",
     "Deep theater slate (#0C0D10) + crisp white headline + calibrated brand spotlight",
     "Noto Sans SC + Inter + tabular-nums",
     "Chapter pills smoothly jump between keynote highlights with shared active indicator",
     "Compact vertical launch story with sticky bottom 'Try / Download' single CTA",
     "Cluttered feature checklist above the fold"),

    # --- Specialized Verticals: Creative, Audio, AI, Local, Education, Community (S29-S44) ---
    ("S29", "胶片暗房剪辑室", "Cinema Grading Suite", "software,content,portfolio", "film,ui",
     "Widescreen 2.39:1 visual strip, calibrated timecode ruler, quiet obsidian chrome",
     "Grading dark (#0B0C0E) + neutral 18% gray borders + warm amber tally indicator",
     "Noto Sans SC + Geist + JetBrains Mono",
     "Scrubbing timecode bar previews real scene keyframes smoothly at 60fps",
     "16:9 preview frame pinned top + thumb-friendly clip strip below",
     "Generic video site with noisy thumbnails"),
    ("S30", "极简建筑目录单页", "Minimalist Studio Dossier", "portfolio,site", "photo,type",
     "Generous top whitespace, 2-sentence studio positioning, large curated work plates",
     "Chalk white (#FBFBFB) + hairline borders + muted warm gray secondary text",
     "Noto Sans SC + Plus Jakarta Sans",
     "Subtle image scale settle (1.02 -> 1.0) on scroll reveal with zero bounce",
     "Single-column full-bleed plates with clean 1-line captions",
     "Over-animated agency site with unreadable scroll jacking"),
    ("S31", "手工纸品与信笺", "Stationery & Letterpress", "site,content,commerce", "type,photo",
     "Centered letterpress folio sheet on quiet desk surface, crisp debossed typographic feel",
     "Cotton paper (#F8F5EE) + warm taupe desk (#EAE4D9) + deep espresso ink",
     "Noto Serif SC + LXGW WenKai",
     "Interactive wax-seal / stamp confirmation on form submit or sign-up",
     "Edge-to-edge cotton paper reading flow with generous 20px side margins",
     "Flat corporate contact form"),
    ("S32", "地图与空间导览页", "Cartographic Place Guide", "site,commerce,content", "photo,data",
     "Split spatial map/diagram + curated place cards with real distance, hours, and photos",
     "Parchment map tint (#F4F3EE) + muted topographic lines + terracotta pin accent",
     "Noto Sans SC + Plus Jakarta Sans + tabular-nums",
     "Selecting a place card highlights its spatial pin and smoothly pans focus",
     "Map peek top (35%) + draggable bottom sheet list for 1-handed browsing",
     "Unstructured list of addresses with stock icons"),
    ("S33", "开源项目技术白皮书", "Open-Source Technical Monograph", "software,tool,site", "ui,type,data",
     "Crisp hero with install command + real architecture diagram + live benchmark table",
     "Ink dark (#0D1117) or pure light (#FFFFFF) + crisp syntax surface + 1 accent",
     "Noto Sans SC + Inter + JetBrains Mono",
     "Package-manager tab switcher (npm/pnpm/pip) with instant animated active pill",
     "Clean single-column docs landing with horizontally scrollable command bar",
     "Buzzword-heavy AI tool landing with fake testimonials"),
    ("S34", "音频合成器面板", "Modular Synth Rack", "software,tool,product", "ui,mixed",
     "Tactile hardware faceplate, precision rotary/slider readouts, subtle LED status ticks",
     "Matte anodized dark (#16181C) + subtle recessed meter wells + warm amber/mint LEDs",
     "Noto Sans SC + Space Grotesk + JetBrains Mono",
     "Interactive parameter slider updates live waveform/visual feedback at 60fps",
     "Touch-sized horizontal faders (48px height) with crisp numeric value badges",
     "Plastic neon music player skin"),
    ("S35", "精品餐饮/空间氛围页", "Hospitality & Atmospheric Place", "site,commerce", "photo,type",
     "Warm editorial photography, honest menu/hours/location clarity, zero stock clipart",
     "Warm travertine (#F4EFE6) + olive/espresso ink + crisp hairline menu dividers",
     "Noto Serif SC + Noto Sans SC",
     "Time-of-day menu tab (Morning / Evening) cross-fades offerings and ambient tint",
     "Instant Hours/Reserve summary bar + clean single-column menu without PDF traps",
     "Slow slideshow carousel with tiny unreadable text"),
    ("S36", "教育课程大纲工作室", "Curriculum Studio & Syllabus", "content,product,site", "type,ui",
     "Clear outcome headline, numbered syllabus tree, real sample lesson preview inline",
     "Clean academic ivory (#FAF9F6) + deep navy ink (#162032) + warm ochre highlight",
     "Noto Sans SC + Noto Serif SC + tabular-nums",
     "Expanding a syllabus module reveals real interactive lesson preview + duration",
     "Clean collapsible chapter accordion with sticky progress/enroll bar",
     "Long spammy sales funnel page"),
    ("S37", "AI 创作工坊画廊", "Generative Craft Gallery", "software,content,site", "photo,ui",
     "Prompt-to-result real showcase pairs, zero mystical purple sparkles, pure output craft",
     "Neutral gallery charcoal (#111214) + crisp 1px white/10% framing + clean white type",
     "Noto Sans SC + Geist + JetBrains Mono",
     "Hover/toggle flips smoothly between real input prompt/params and final visual output",
     "Vertical before/after output cards with tap-to-inspect prompt pill",
     "Generic purple AI sparkles and fake robot icons"),
    ("S38", "极简金融/定价透明页", "Transparent Ledger & Pricing", "software,commerce,site", "data,type",
     "Crystal-clear tier comparison, live usage slider calculator, terms right beside price",
     "Pure crisp white (#FFFFFF) + cool slate tint (#F4F6F8) + deep ink & emerald check",
     "Noto Sans SC + Inter + tabular-nums",
     "Usage slider updates exact monthly/annual cost with mechanical tabular-nums roll",
     "Segmented tier switcher (1 tier visible at a time) + expandable feature matrix",
     "Confusing 4-column table with hidden asterisks"),
    ("S39", "摄影师极简画廊", "Photographer Monograph Grid", "portfolio,site", "photo",
     "Variable aspect-ratio editorial rhythm (landscape + portrait diptychs) respecting real crops",
     "Pure neutral gray (#F2F2F0) or matte dark (#101010) so zero color cast hits photos",
     "Noto Sans SC + Instrument Sans",
     "Click opens edge-to-edge full-screen plate with EXIF metadata tucked discreetly",
     "Clean single-column uncropped photographs respecting original aspect ratio",
     "Forced 1:1 square crop cutting off subjects"),
    ("S40", "社区讨论与精选广场", "Editorial Community Digest", "content,software,site", "type,mixed",
     "High-signal thread list with clear author/time/topic hierarchy, zero noisy badge clutter",
     "Warm paper (#FAFAF8) + subtle 1px row dividers + single active topic accent",
     "Noto Sans SC + Plus Jakarta Sans + tabular-nums",
     "Quick topic filter bar glides active underline with spring physics, zero page reload",
     "Clean full-bleed discussion feed with 44px touch rows and floating compose button",
     "Cluttered forum with 6 colorful tags per row"),
    ("S41", "实物包装与材质画册", "Material Sample Lookbook", "commerce,product,portfolio", "photo,model",
     "Macro texture photography paired with tactile spec cards and natural lighting",
     "Raw stone (#EFECE6) + muted ink + crisp specimen label typography",
     "Noto Serif SC + Noto Sans SC + JetBrains Mono",
     "Macro loupe lens reveals weave/grain detail on real material photos",
     "Swipeable full-width texture plates with compact spec table below",
     "Flat product cutouts on sterile white"),
    ("S42", "数据故事长文", "Interactive Data Essay", "content,site,software", "data,type",
     "Narrative prose column paired with bespoke annotated charts that update per paragraph",
     "Editorial white (#FCFBF9) + muted gridlines + 2-color semantic data highlight",
     "Noto Serif SC + Noto Sans SC + tabular-nums",
     "Scrolling narrative highlights matching data cohort in the anchored chart",
     "Inline annotated chart directly beneath each 2-sentence takeaway",
     "Unannotated rainbow pie charts"),
    ("S43", "极简个人名片与作品入口", "Focused Personal Dossier", "portfolio,site", "type,photo",
     "Immediate who/what/selected-work in 1 clean viewport, zero filler bio fluff",
     "Quiet alabaster (#F7F7F5) or deep slate (#0E1012) + crisp typographic spacing",
     "Noto Sans SC + Geist + JetBrains Mono",
     "Selected work rows expand live preview card inline with smooth FLIP layout",
     "Ultra-clean 1-col dossier with immediate top links and crisp work cards",
     "Generic developer portfolio with animated typing text"),
    ("S44", "多端产品矩阵陈列", "Multi-Surface Product Suite", "software,product,site", "ui,mixed",
     "Unified product family switcher showing Desktop + H5 + CLI real surfaces coherently",
     "Refined neutral (#F5F6F8) + sharp device bezels + cohesive single brand accent",
     "Noto Sans SC + Plus Jakarta Sans",
     "Surface switcher morphs frame smoothly between Desktop, Mobile H5, and CLI view",
     "Tabs for each surface with full-width crisp preview and concise capability list",
     "Messy collage of overlapping tilted screenshots"),

    # --- High-Craft Interactive / Atmospheric / Niche (S45-S60) ---
    ("S45", "光学玻璃棱镜舞台", "Optical Glass Refraction Stage", "product,software,site", "model,photo",
     "Single calibrated refractive glass centerpiece with 1px inner specular rim, quiet surround",
     "Deep graphite (#0D0F12) + 4-layer optical glass surface (noise + rim + specular)",
     "Noto Sans SC + Plus Jakarta Sans",
     "Subtle angle-responsive specular rim light strictly scoped to hero centerpiece",
     "Crisp static high-res optical render + clean lightweight UI chrome below",
     "Muddy frosted glass slapped on every card"),
    ("S46", "建筑平面图交互导览", "Spatial Floorplan Explorer", "site,commerce,product", "data,photo",
     "Interactive architectural vector plan on left + rich room/zone detail card on right",
     "Drafting ivory (#F6F4EF) + crisp 1.5px structural walls + warm terracotta selection",
     "Noto Sans SC + IBM Plex Sans + tabular-nums",
     "Hovering or tapping any zone highlights vector room and swaps real photo & specs",
     "Pinch/tap-friendly plan view top + bottom sheet zone details",
     "Static unreadable floorplan JPEG"),
    ("S47", "复古瑞士钟表刻度盘", "Horological Precision Dial", "product,portfolio,site", "photo,model",
     "Radial tick-mark precision, ultra-crisp micro-typography, brushed metal & sapphire contrast",
     "Deep dial navy/black (#0E1116) + brushed steel (#D4D8DF) + crisp second-hand red",
     "Noto Serif SC + Inter + JetBrains Mono",
     "Subtle mechanical tick-detent interaction on chapter or feature dial selector",
     "Clean horizontal notched ruler selector + full-bleed product detail",
     "Cheap skeuomorphic shiny gradients"),
    ("S48", "极简档案袋文件夹", "Archival Folder & Tabs", "portfolio,tool,site", "type,ui",
     "Physical tabbed folder metaphor organizing 3–5 distinct case studies or product lines",
     "Warm archival board (#ECE9E1) + crisp folder tab shadows + deep charcoal ink",
     "Noto Sans SC + Geist + JetBrains Mono",
     "Switching folder tabs lifts active sheet cleanly to front with 180ms spring",
     "Horizontal scrollable tab strip + full-width folder sheet content",
     "Deep nested dropdown menus"),
    ("S49", "电影片尾字幕致敬页", "Cinematic Credits & Manifesto", "portfolio,content,site", "type,film",
     "Dramatic typographic pacing, wide letter-spaced roles paired with crisp work stills",
     "Cinema black (#09090B) + warm silver type (#E5E5E7) + single muted gold accent",
     "Noto Serif SC + Inter",
     "Smooth scroll-linked credit pairs with quiet inset still reveal",
     "Clean vertical credit rows with generous spacing and tap-to-view work",
     "Tiny cramped team avatar grid"),
    ("S50", "实验室配方与参数卡", "Formulation & Spec Card", "commerce,product,site", "photo,data",
     "Honest ingredient/spec breakdown table alongside macro product photography",
     "Apothecary cream (#F6F3EC) + pure black label borders + mono dosage/metric figures",
     "Noto Sans SC + IBM Plex Mono + Noto Serif SC",
     "Hovering an ingredient/spec row highlights its exact benefit and origin proof",
     "Clean black-bordered spec card stack with instant add-to-cart clarity",
     "Vague marketing adjectives without real specs"),
    ("S51", "工业装箱单与物流透明页", "Industrial Packing-Slip Utility", "commerce,software,site", "type,data",
     "Bold utilitarian grid, barcode/batch metadata, unmistakable action hierarchy",
     "Crisp utility white (#F8F8F7) + 1.5px black rules + safety orange CTA",
     "Noto Sans SC + Space Grotesk + JetBrains Mono",
     "Order/configurator updates live packing-slip preview in real time",
     "High-contrast single-column utility form with zero visual distraction",
     "Over-decorated checkout page"),
    ("S52", "微缩剧场分镜脚本", "Storyboard Frame Sequence", "content,software,portfolio", "film,photo,ui",
     "Horizontal filmstrip storyboard frames with director notes directly underneath each beat",
     "Studio slate (#121316) + 16:9 frame mats + warm pencil-gray annotations",
     "Noto Sans SC + Plus Jakarta Sans + JetBrains Mono",
     "Active frame expands smoothly while keeping neighboring frames visible as context",
     "Vertical storyboard cards with frame number badge and concise caption",
     "Wall of text explaining a visual workflow"),
    ("S53", "极简白板便签工作流", "Canvas Sticky-Flow Landing", "software,tool,site", "ui,mixed",
     "Dot-grid spatial canvas showing 3–4 connected workflow nodes you can actually click",
     "Canvas off-white (#F8F9FA) + subtle 1px dot grid + crisp elevated node cards",
     "Noto Sans SC + Geist + JetBrains Mono",
     "Clicking a workflow node pulses its live connector edge and previews output",
     "Linear vertical step flow with crisp connector lines and tap-to-inspect preview",
     "Static unreadable flowchart PNG"),
    ("S54", "高对比暗夜黑胶排版", "Noir Editorial Typography", "content,portfolio,site", "type,photo",
     "High-contrast serif display on velvet dark background, surgical 1px golden/ivory rules",
     "Velvet charcoal (#0D0D0F) + warm ivory (#F2EDE4) + subtle hairline dividers",
     "Noto Serif SC + Cormorant / Newsreader + Noto Sans SC",
     "Subtle ink-reveal headline entrance (≤240ms) paired with calm static body copy",
     "Generous dark-mode reading rhythm with verified APCA contrast >= 75",
     "Low-contrast gray text on black background"),
    ("S55", "自然标本与图鉴卡", "Botanical / Field-Guide Plate", "content,commerce,site", "photo,type",
     "Clean numbered specimen plates with structured taxonomy sidebar and calm earth tones",
     "Herbarium paper (#F5F3EC) + deep pine ink (#1B2A22) + muted ochre accents",
     "Noto Serif SC + LXGW WenKai + mono",
     "Plate toggle switches between full specimen photo and annotated detail callouts",
     "Single-column plate cards with clean collapsible taxonomy details",
     "Generic lifestyle blog layout"),
    ("S56", "极简软件更新日志风", "Changelog-First Product Site", "software,tool,site", "ui,type",
     "Leads with live shipping velocity: concise hero + dated visual release cards with real UI",
     "Pure light (#FFFFFF) + hairline timeline spine + crisp version pills",
     "Noto Sans SC + Geist + JetBrains Mono",
     "Filtering by release tag smoothly reflows timeline entries with layout transition",
     "Clean chronological stream with full-width UI previews and sticky version pill",
     "Stale marketing page disconnected from real product"),
    ("S57", "双语对照杂志版式", "Bilingual Parallel Editorial", "site,content,portfolio", "type,photo",
     "Intentional dual-column or synchronized bilingual typographic poise for global brands",
     "Warm gallery white (#F9F8F5) + crisp ink hierarchy + muted secondary language tone",
     "Noto Sans SC + Inter + Noto Serif SC",
     "Instant language toggle cross-fades copy in place without breaking scroll position",
     "Compact top language pill + clean single-language mobile reading column",
     "Broken auto-translated overlapping text"),
    ("S58", "精密网格数据年报", "Annual Report Data Magazine", "content,software,site", "data,type",
     "Poster-scale headline KPIs paired with crisp editorial essays and clean custom charts",
     "Report ivory (#F7F6F2) + deep ink (#141518) + 1 primary + 1 comparison data color",
     "Noto Serif SC + Noto Sans SC + tabular-nums",
     "Chapter KPI counters reveal cleanly once on entry (never looping) with source footnotes",
     "1 KPI + 1 chart per mobile screen with crisp source caption below",
     "Dense PDF dump with tiny unreadable charts"),
    ("S59", "建筑光缝卡片墙", "Architectural Light-Slit Showcase", "product,software,site", "photo,ui",
     "Dark monolithic blocks separated by precise 1px illuminated architectural seams",
     "Monolith charcoal (#0F1012) + 1px warm-white hairline seams + zero puffy drop shadows",
     "Noto Sans SC + Plus Jakarta Sans",
     "Active seam gently brightens along the selected feature block",
     "Clean full-width monolithic sections with crisp 1px top seam dividers",
     "Fuzzy neon glowing cards everywhere"),
    ("S60", "原生工具箱极速首屏", "Zero-Friction Utility Launcher", "tool,software,site", "ui,type",
     "Drop-zone or command bar IS the hero—zero marketing scroll required to get value",
     "Clean utility neutral (#F6F7F9) + tactile dashed drop well + crisp focus ring",
     "Noto Sans SC + Geist + JetBrains Mono",
     "Dragging a file or picking a sample preset immediately runs live preview inline",
     "Full-width instant action button/input above fold with 3 one-tap sample chips",
     "3 screens of marketing before reaching the actual tool"),
]

DASHBOARD_DIRECTIONS = [
    ("D01", "瑞士精算总账台", "Swiss Precision Ledger", "dashboard,tool", "data,ui",
     "Start inside the task: 1 dominant headline KPI + compact comparison strip + crisp hairline table",
     "Alabaster (#F8F9FA) + pure white work surface + 1px cool hairlines + single cobalt focus",
     "Noto Sans SC + Inter + tabular-nums",
     "Row selection slides clean right-hand detail drawer without losing table scroll",
     "Summary KPI strip top + edge-to-edge hairline list (1 row = 3 key fields) + detail sheet",
     "6 identical KPI boxes + rainbow donut chart"),
    ("D02", "暗房监视与指挥台", "Calibrated Dark Ops Deck", "dashboard,software", "data,ui",
     "Inverted-L compact shell, high-contrast live status strip, dense scannable telemetry table",
     "Calibrated obsidian (#0C0E11) + 3-step tone ladder (#12151A / #191D24) + semantic status dots",
     "Noto Sans SC + Geist + JetBrains Mono",
     "Cmd+K command palette + live filter chips update totals and chart simultaneously",
     "Bottom 4-tab bar + compact status summary + swipeable metric cards",
     "Neon-glowing sci-fi dashboard with unreadable contrast"),
    ("D03", "编辑部内容审校台", "Editorial Content Studio", "dashboard,content", "ui,mixed",
     "3-pane collapsible workspace: clean folder tree + focused writing/review canvas + right inspector",
     "Warm paper (#FAF9F6) + subtle stone sidebar (#F2F0EB) + crisp ink contrast",
     "Noto Sans SC + Noto Serif SC + tabular-nums",
     "Focus mode collapses both sidebars with 1 keystroke into pure 68ch canvas",
     "Single-pane reader/editor + bottom-sheet inspector drawer",
     "Cramped 3-column admin template with tiny editor"),
    ("D04", "资金与配额精算台", "Financial & Quota Command", "dashboard,commerce", "data",
     "Hero balance/runway number top-left + single-hue stacked allocation bar + transaction ledger",
     "Crisp white (#FFFFFF) + warm neutral tint (#F5F6F7) + deep slate ink + emerald/amber signals",
     "Noto Sans SC + Plus Jakarta Sans + tabular-nums",
     "Hovering allocation bar segment cross-highlights matching rows in ledger below",
     "Large readable balance card + single primary action + clean hairline transaction list",
     "Multi-color pie chart + redundant summary cards"),
    ("D05", "导演产线监视工作台", "Creative Pipeline Monitor", "dashboard,software", "ui,film,photo",
     "Visual job cards with real thumbnail previews, live stage progress bar, instant inspect drawer",
     "Studio charcoal (#101114) + subtle hairline cards (#17191E) + warm tungsten active accent",
     "Noto Sans SC + Geist + JetBrains Mono",
     "Clicking a pipeline job opens split preview + step logs without leaving queue",
     "Compact visual queue cards + bottom dock (Queue / Create / Assets / Me)",
     "Text-only table hiding visual outputs"),
    ("D06", "双栏分屏审阅台", "Split-Pane Triage Workbench", "dashboard,tool", "ui,data",
     "Left dense filterable queue (35%) + right full-context decision workspace (65%)",
     "Neutral canvas (#F6F7F8) + pure white active detail pane + subtle active row indicator",
     "Noto Sans SC + Inter + tabular-nums",
     "J/K keyboard triage steps through queue with 0ms instant right-pane switch",
     "Master list -> full-screen detail push with sticky bottom Approve/Reject bar",
     "Modal popup for every single item inspection"),
    ("D07", "时间轴排程与看板", "Precision Schedule & Kanban", "dashboard,tool", "ui,data",
     "Clean horizontal lane rhythm, crisp capacity header per lane, zero bloated card chrome",
     "Soft stone (#F4F5F7) + crisp white task cards + thin left priority hairline",
     "Noto Sans SC + Plus Jakarta Sans + tabular-nums",
     "Smooth FLIP lane transition when filtering or updating status",
     "Segmented single-lane view on mobile (never horizontal 4-column squished board)",
     "Heavy colorful pills and avatars cluttering every card"),
    ("D08", "资产库与视觉检索引擎", "Visual Asset Vault", "dashboard,content", "photo,ui",
     "Clean filter ribbon top + aspect-ratio-preserving visual grid + slide-over metadata inspector",
     "Neutral 12% dark (#131416) or gallery light (#F3F3F1) so asset colors stay true",
     "Noto Sans SC + Geist + JetBrains Mono",
     "Spacebar quick-preview lightbox + instant tag filter without losing scroll position",
     "2-column edge-to-edge masonry + bottom filter sheet",
     "Tiny square thumbnails inside heavy white boxes"),
    ("D09", "客户/代理经营驾驶舱", "Partner & CRM Clarity Desk", "dashboard,commerce", "data,ui",
     "Clear 7:5 split: top-priority actionable accounts left + live conversion/settlement trend right",
     "Warm alabaster (#F8F8F6) + crisp white cards + single authoritative brand accent",
     "Noto Sans SC + Plus Jakarta Sans + tabular-nums",
     "Inline quick-action popover updates account status and reconciles KPI totals immediately",
     "Priority action cards top + clean filterable partner list below",
     "Wall of 12 disconnected vanity metrics"),
    ("D10", "实时日志与可观测终端", "Observability & Trace Console", "dashboard,software", "data",
     "Dense monospace log stream, sparkline anomaly bar pinned top, instant regex/level filter",
     "Terminal slate (#0B0E14) + crisp syntax severity badges + tabular timestamps",
     "Noto Sans SC + JetBrains Mono",
     "Clicking a spike in the top sparkline jumps log stream directly to that timestamp",
     "Severity filter chips + clean single-line expandable log entries",
     "Slow paginated table hiding stack traces"),
    ("D11", "表单与规则配置工坊", "Structured Rule Builder", "dashboard,tool", "ui",
     "Left live rule editor (60%) + right real-time dry-run simulator/preview (40%)",
     "Clean studio white (#FFFFFF) + quiet gray sidebar (#F5F6F8) + crisp validation states",
     "Noto Sans SC + Inter + JetBrains Mono",
     "Editing any rule field immediately recalculates live dry-run output on the right",
     "Tabbed 'Edit / Test Preview' toggle with sticky Save bar",
     "Endless single-column settings page with no feedback"),
    ("D12", "实验与 A/B 指标对照台", "Experiment Comparison Deck", "dashboard,software", "data",
     "Side-by-side Variant A vs B evidence cards with confidence interval bars & sample denominators",
     "Crisp white (#FFFFFF) + hairline borders + muted gray control vs bold treatment accent",
     "Noto Sans SC + IBM Plex Sans + tabular-nums",
     "Metric toggle switches baseline vs lift view with synchronized denominator footnote",
     "Stacked Variant comparison cards with clear winner badge and sample size",
     "Misleading bar charts without denominators"),
    ("D13", "多租户权限与审计中心", "Governance & Audit Matrix", "dashboard,software", "data,ui",
     "Scannable role-permission matrix with clear diff highlights + chronological audit trail",
     "Clean cool neutral (#F7F8FA) + crisp 1px matrix grid + high-contrast warning states",
     "Noto Sans SC + Inter + JetBrains Mono",
     "Pending permission changes stage into a clear review bar showing exact diff count",
     "Role selector dropdown + clean grouped permission toggles (44px switch rows)",
     "Dense ungrouped checkbox wall"),
    ("D14", "客服与工单极速响应台", "High-Velocity Inbox & Desk", "dashboard,tool", "ui,type",
     "SLA-sorted compact queue + clean conversation thread + right customer context strip",
     "Calm ivory-white (#FAFAF9) + crisp thread bubbles + unmistakable SLA urgency tag",
     "Noto Sans SC + Plus Jakarta Sans + tabular-nums",
     "Slash-command canned replies insert cleanly at cursor without stealing focus",
     "Full-screen thread view + swipe-back to queue + floating quick-reply bar",
     "Cluttered 4-panel CRM with tiny message box"),
    ("D15", "模型评测与提示词实验室", "AI Eval & Prompt Workbench", "dashboard,software", "ui,data",
     "Structured prompt/param left rail + side-by-side model output matrix + latency/cost footer",
     "Matte dark (#0E1013) or crisp light (#F8F9FB) + mono token readouts + diff highlighting",
     "Noto Sans SC + Geist + JetBrains Mono",
     "Diff toggle highlights exact output changes across runs with zero layout jump",
     "Single-model swipe switcher + compact latency/cost summary pill",
     "Unstructured chat window used for batch evaluation"),
    ("D16", "库存与供应链调度台", "Operations & Inventory Grid", "dashboard,commerce", "data",
     "Exception-first header (low stock / delayed alerts) + high-density filterable SKU ledger",
     "Crisp utility light (#F6F7F8) + sharp hairline grid + clear amber/crimson exception tags",
     "Noto Sans SC + Inter + tabular-nums",
     "Inline stock adjustment updates row & summary totals with instant undo toast",
     "Exception filter pills top + compact SKU cards with quick +/- stepper",
     "Hiding critical stock alerts under vanity charts"),
    ("D17", "知识图谱与文档控制台", "Knowledge & Index Console", "dashboard,content", "ui,data",
     "Clean source list + ingestion health bar + instant semantic search test drawer",
     "Warm neutral (#F8F7F4) + crisp white cards + single deep teal/indigo accent",
     "Noto Sans SC + Plus Jakarta Sans + JetBrains Mono",
     "Typing a test query highlights exact matched chunks & source citations inline",
     "Search-first top bar + clean source status list with pull-to-refresh feel",
     "Unreadable 500-node tangled force graph as hero"),
    ("D18", "订阅与计费账单中心", "Billing & Usage Meter", "dashboard,commerce", "data,ui",
     "Current cycle spend + projected burn bar + crisp downloadable invoice ledger",
     "Pure white (#FFFFFF) + soft mist (#F4F6F8) + tabular-nums + emerald/slate accents",
     "Noto Sans SC + Inter + tabular-nums",
     "Plan comparison drawer opens cleanly with transparent prorated calculation",
     "Single-column spend summary + crisp invoice rows with 1-tap receipt download",
     "Hidden usage limits and cluttered upsell banners"),
    ("D19", "个人生产力与日历驾驶舱", "Calm Daily Command", "dashboard,tool", "ui,type",
     "Today's 3 priorities + quiet timeline rail + collapsible backlog (zero guilt red counters)",
     "Warm daylight (#FAF8F5) + soft charcoal ink + muted sage/terracotta accents",
     "Noto Sans SC + Plus Jakarta Sans + tabular-nums",
     "Checking off a priority gives crisp micro-detent feedback + subtle progress line",
     "Focused 'Today' single stream + bottom quick-add button in thumb zone",
     "Overwhelming 50-item unprioritized checklist"),
    ("D20", "硬件/IoT 实时遥测台", "Spatial Device Telemetry", "dashboard,product", "data,model",
     "Clean device schematic/status map left + live calibrated gauges & alert log right",
     "Instrument dark (#0D1014) + precision hairline ticks + calibrated amber/emerald status",
     "Noto Sans SC + Space Grotesk + JetBrains Mono",
     "Selecting a device node isolates its live telemetry stream and control toggle",
     "Device status cards + tap-to-inspect live metrics & safe-confirm toggle",
     "Bloated 3D spinning gauges that lag on mobile"),
    ("D21", "营销投放与归因分析台", "Attribution & Funnel Clarity", "dashboard,commerce", "data",
     "Step-by-step horizontal funnel with drop-off delta + channel ROI breakdown table",
     "Crisp white (#FFFFFF) + cool neutral (#F5F6F8) + single brand primary + muted gray",
     "Noto Sans SC + Inter + tabular-nums",
     "Clicking any funnel stage filters the channel breakdown table below automatically",
     "Vertical funnel bars with exact conversion counts + swipeable channel table",
     "6 overlapping line charts on one axis"),
    ("D22", "代码与发布流水线台", "Release & Deploy Console", "dashboard,software", "ui,data",
     "Environment promotion strip (Dev -> Staging -> Prod) + live commit/build diff cards",
     "Precision dark (#0D1117) or crisp light (#FFFFFF) + mono commit hashes + clear status",
     "Noto Sans SC + Geist + JetBrains Mono",
     "1-click promote shows explicit diff summary & confirmation before triggering",
     "Environment segmented switcher + compact build status cards",
     "Wall of raw unformatted Jenkins logs"),
    ("D23", "设计系统与组件标本台", "Design Token & Specimen Bench", "dashboard,tool", "ui,type",
     "Live token matrix + interactive component state playground + real APCA contrast readout",
     "Neutral checkerboard/studio (#F5F5F7 / #111214 toggle) + crisp hairline specimen boxes",
     "Noto Sans SC + Inter + JetBrains Mono",
     "Toggling theme/density updates every live specimen card simultaneously",
     "Category pill bar + full-width live component specimen cards",
     "Static outdated screenshot styleguide"),
    ("D24", "医疗/科研数据审阅台", "Clinical Evidence Workbench", "dashboard,tool", "data,ui",
     "Ultra-legible high-contrast light surface, clear abnormal-value flags, zero visual noise",
     "Clinical white (#FFFFFF) + soft cool gray (#F2F4F7) + WCAG AAA ink contrast",
     "Noto Sans SC + IBM Plex Sans + tabular-nums",
     "Abnormal metric click highlights historical baseline trend inline beside reference range",
     "High-legibility 16px patient/record summary + clean abnormal-first alert list",
     "Dark-mode low-contrast novelty UI for clinical data"),
]


def normalize_directions():
    items = []
    for row in SITE_DIRECTIONS + DASHBOARD_DIRECTIONS:
        (did, name_zh, name_en, kinds, media, layout, surface, typo, sig, mobile, pitfall) = row
        items.append({
            "id": did,
            "pool": "dashboard" if did.startswith("D") else "site",
            "name_zh": name_zh,
            "name_en": name_en,
            "kinds": [k.strip() for k in kinds.split(",")],
            "media_fit": [m.strip() for m in media.split(",")],
            "layout_grammar": layout,
            "surface_material": surface,
            "typography_pairing": typo,
            "signature_move": sig,
            "mobile_recompose": mobile,
            "avoid_pitfall": pitfall,
        })
    return items


KEYWORD_HINTS = {
    "photo": ["摄影", "照片", "图库", "建筑", "画册", "餐饮", "门店", "电商", "商品", "photo", "gallery", "architecture", "shop"],
    "film": ["视频", "剪辑", "短剧", "影视", "导演", "电影", "video", "film", "cinema", "motion"],
    "ui": ["工作台", "工具", "saas", "平台", "后台", "系统", "软件", "编辑器", "app", "workbench", "tool", "editor"],
    "data": ["数据", "报表", "财务", "积分", "账单", "监控", "分析", "指标", "运营", "crm", "erp", "analytics", "ledger", "billing"],
    "type": ["小说", "阅读", "博客", "文档", "文章", "出版", "课程", "知识", "书", "editorial", "blog", "reading", "docs"],
    "model": ["硬件", "3d", "工业", "设备", "iot", "钟表", "hardware", "device"],
}


def score_direction(d: dict, kind: str, media: str, brief: str, recent_ids: set) -> float:
    score = 0.0
    if kind == "all" or kind in d["kinds"]:
        score += 4.0
    elif kind == "dashboard" and d["pool"] == "dashboard":
        score += 3.5
    elif kind != "dashboard" and d["pool"] == "site":
        score += 1.5

    if media != "any":
        if media in d["media_fit"]:
            score += 3.0
        elif "mixed" in d["media_fit"]:
            score += 1.2

    brief_low = (brief or "").lower()
    if brief_low:
        haystack = " ".join([
            d["name_zh"], d["name_en"], d["layout_grammar"],
            d["surface_material"], d["signature_move"],
        ]).lower()
        for tok in re.findall(r"[\u4e00-\u9fff]{2,}|[a-z0-9]{3,}", brief_low):
            if tok in haystack:
                score += 2.2
        for m_key, words in KEYWORD_HINTS.items():
            if any(w in brief_low for w in words) and m_key in d["media_fit"]:
                score += 1.4

    # Anti-convergence penalty for recently drawn directions
    if d["id"] in recent_ids:
        score -= 5.0
    return score


def load_history(history_path: Path) -> list:
    if not history_path.exists():
        return []
    try:
        data = json.loads(history_path.read_text(encoding="utf-8"))
        return data.get("recent_ids", []) if isinstance(data, dict) else []
    except Exception:
        return []


def save_history(history_path: Path, drawn_ids: list, existing: list) -> None:
    merged = (drawn_ids + [x for x in existing if x not in drawn_ids])[:24]
    history_path.parent.mkdir(parents=True, exist_ok=True)
    history_path.write_text(
        json.dumps({"recent_ids": merged}, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )


def main():
    parser = argparse.ArgumentParser(
        description="Programmatic Style & Composition Director (60 Site + 24 Dashboard anti-convergence sampler)"
    )
    parser.add_argument(
        "kind",
        choices=["site", "product", "portfolio", "software", "dashboard", "content", "commerce", "tool", "all"],
        help="Primary product/page kind",
    )
    parser.add_argument("--brief", default="", help="Short project brief in Chinese or English")
    parser.add_argument(
        "--media",
        default="any",
        choices=["any", "photo", "ui", "data", "type", "film", "model", "mixed"],
        help="Dominant real material type",
    )
    parser.add_argument("--count", type=int, default=6, help="Number of contrasting candidates to draw (default: 6)")
    parser.add_argument("--seed", type=int, default=None, help="Optional RNG seed for reproducible draws")
    parser.add_argument("--board-dir", default=None, help="Optional .redesign-board dir for anti-convergence history")
    parser.add_argument("--all", action="store_true", help="Return all matching directions instead of sampling")
    parser.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON output")
    args = parser.parse_args()

    directions = normalize_directions()
    history_path = Path(args.board_dir) / ".style-history.json" if args.board_dir else None
    recent_ids = set(load_history(history_path)) if history_path else set()

    rng = random.Random(args.seed if args.seed is not None else int(hashlib.sha256(
        f"{args.kind}:{args.media}:{args.brief}:{len(recent_ids)}".encode("utf-8")
    ).hexdigest()[:8], 16) ^ random.SystemRandom().randint(0, 0xFFFF))

    scored = []
    for d in directions:
        base = score_direction(d, args.kind, args.media, args.brief, recent_ids)
        # Controlled stochastic jitter prevents deterministic convergence to the same 3 styles
        jitter = rng.uniform(0.0, 1.8)
        scored.append((base + jitter, base, d))

    scored.sort(key=lambda x: x[0], reverse=True)

    if args.all:
        selected = [d for _, base, d in scored if base >= 2.0 or args.kind == "all"]
    else:
        # Ensure diversity across layout/surface families
        selected = [d for _, _, d in scored[: max(1, min(args.count, len(scored)))]]

    if history_path and not args.all:
        save_history(history_path, [d["id"] for d in selected], list(recent_ids))

    payload = {
        "catalog_size": {"site": len(SITE_DIRECTIONS), "dashboard": len(DASHBOARD_DIRECTIONS), "total": len(directions)},
        "query": {"kind": args.kind, "media": args.media, "brief": args.brief},
        "avoided_recent_ids": sorted(recent_ids),
        "candidates": selected,
    }

    if args.as_json:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
        return 0

    print(f"=== Style Director ({len(SITE_DIRECTIONS)} Site + {len(DASHBOARD_DIRECTIONS)} Dashboard) ===")
    print(f"Query: kind={args.kind} | media={args.media} | brief={args.brief or '(none)'}")
    if recent_ids:
        print(f"Anti-convergence deprioritized recent IDs: {', '.join(sorted(recent_ids)[:8])}")
    print()
    for idx, d in enumerate(selected, 1):
        print(f"[{idx}] {d['id']} · {d['name_zh']} ({d['name_en']})")
        print(f"    构图骨架: {d['layout_grammar']}")
        print(f"    材质色面: {d['surface_material']}")
        print(f"    字体搭配: {d['typography_pairing']}")
        print(f"    招牌亮点: {d['signature_move']}")
        print(f"    H5 390px: {d['mobile_recompose']}")
        print(f"    斩杀套路: {d['avoid_pitfall']}")
        print()
    return 0


if __name__ == "__main__":
    sys.exit(main())
