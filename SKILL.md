---
name: frontend-redesign-architect
description: End-to-end Desktop + Native-Feel Mobile H5 UI/UX redesign, clean-slate total rebuild & visual asset architect from live web apps, codebases, or screenshots without editing src/ before human approval. Supports Mode A (Audit & Redesign, 1440x900 live capture) and Mode B (Clean-Slate Total Rebuild under visual quarantine). Enforces Three Hard Stop Gates (Diagnosis -> Visual Review Canvas & Standalone HTML Demo -> Real Code), Adaptive Dual-Shell Mobile H5 Craft (390x844 & 375x667 Fail-Closed Playwright Gate), and bundles a zero-dependency local Visual Review Canvas (scripts/review_board.py + assets/review-board.html) with interactive prototype live dual-layer pin/box annotation, split/curtain diffing, and Copy-on-Write page-level lock iteration (v1->vN). Combines Director-Grade Visual Tension, High-Aesthetic Dashboard Craft, 5 Mode Dials + DESIGN.md & Specimen, Three-Tier Anti-Slop Gates, and 7-Layer Visual Asset Pipeline.
---
# frontend-redesign-architect

以产品架构师 + 视觉导演 + 设计工程总监角色，**一站式闭环解决桌面端与移动端 H5 双壳层 UI/UX 重构、零参考全量从零重做、高审美 Dashboard 架构、反向设计术语翻译、导演级第一眼视觉张力、独立 `DESIGN.md` 与可视化规范标本页、交互式视觉评审画板（含交互原型双层批注、新旧对比与按页锁定迭代）、商业级视觉数字资产生产与 9.5–10 分交互工程落地**。坚持 **“底线只管工程力学，不管审美方向（The floor holds mechanics, not direction）”**，既彻底消除廉价 AI 模板味与“PC 硬塞手机壳”，又绝不用教条式死禁令扼杀品牌的表达张力。

## 硬刹车：三段强制停顿门禁（Hard Stop Gates — 严禁偷跑改源码）

无论运行在云端助手还是**本地编码 AI（Claude Code / Cursor / Codex / Antigravity 等）**中，**除非用户在当前指令中显式写明“跳过原型直接改 `src/` 源码”**，否则必须严格遵守以下三段硬停顿，每到达一个 Gate 必须停下来向用户汇报并等待明确确认，绝不允许一口气直接修改项目正式代码：

- **Gate 1 — 诊断与范围确认（只读，禁止写业务代码）**：
  - **Mode A**：完成代码只读摸底 → `1440×900` 实景采图 → 将旧版截屏与 AI 诊断红标写入 `.redesign-board/versions/v1/` 并启动本地评审画板（`python3 scripts/review_board.py --dir .redesign-board`）→ **停下等用户在画板中确认诊断结论与改造范围**。
  - **Mode B**：完成视觉隔离下的纯文本《无头内容与能力清单》剥离 → **停下等用户确认保留的业务边界**。
- **Gate 2 — 设计语言 + 独立 HTML 原型 + 视觉评审画板多轮迭代（严禁修改 `src/` 正式业务源码）**：
  - 只产出根目录/临时目录的 **`DESIGN.md`**（含 5 大风格旋钮 + 双端组件替换契约表）+ **独立视觉规范标本页（`design-specimen.html`）** + **可交互独立 HTML 演示原型（`preview-demo.html`）**，并在交付前跑通 `scripts/layout_validator.py --mobile`（桌面 `1440×900` + 移动端 `390×844` & `375×667` 三视口 Fail-Closed 硬门禁，0 ERROR 才允许交付）。
  - 将 `v2` 截屏/原型及 AI 设计理念蓝标写入 `.redesign-board/versions/v2/`，启动评审画板供用户切换 `v1/v2`、拉卷帘对比、在「交互原型」桌面/H5 双视口上直接打图钉/框选批注。
  - **按页锁定增量迭代（Copy-on-Write）**：若用户在画板保存了 `versions/vN/user-feedback.json` 并发起迭代（`v2 → v3 → v4 → v5`），读取 `references/review-canvas-protocol.md`，**只重绘有批注的页面**，其余未批注页面在 `manifest.json` 中标记 `locked: true` 与 `inherited_from: "vN"` 零改动继承。
  - **严格禁止**在此阶段修改 `src/` 下的任何 React/Vue/TSX/CSS 正式源码，禁止借“顺手落地”名义提前改代码。
  - 交付画板链接/原型后 **强制停下**，等用户亲眼看效果并明确回复“确认定稿，可以开始改正式代码”。
- **Gate 3 — 正式源码落地与实景验收（仅在 Gate 2 获用户明示批准后执行）**：
  - 按定稿后的 `DESIGN.md`、HTML 演示原型与最新定稿版本（`vN`）分波次修改 `src/` 正式前端代码（严禁触碰后端 API、鉴权、数据结构与契约测试）。
  - 跑通构建、单测、契约核验与 `1440×900` + `390×844` / `375×667` 实景回归验收。

## 双模式入口（Mode Selector — 第一步先定模式）

- **Mode A：诊断式重构（Audit & Redesign，默认）** — 先 `1440×900` 实景采图、原图标注并写入评审画板 `v1`（Gate 1）→ 再出 `DESIGN.md`、独立 HTML 原型并写入画板 `v2` 支持多轮批注迭代（Gate 2）→ 用户定稿后再改代码（Gate 3）。
- **Mode B：零参考全量从零重构（Clean-Slate Total Rebuild）** — 适用于用户明确要求**“直接全部重构前端，只保留核心内容，从零重新设计整套效果，不被旧设计影响”**的场景。加载 `references/clean-slate-rebuild.md`，跳过旧截图标注，纯文本剥离《无头内容与能力清单》（Gate 1）→ 同样必须先出 `DESIGN.md` 与独立 HTML 演示原型并接入评审画板供用户批注迭代（Gate 2）→ 定稿后再动 `src/`（Gate 3）。

## Bundled References, Assets & Audit Scripts

按模式与阶段按需加载以下内置模块（渐进披露，避免上下文膨胀）：

- `references/mobile-h5-craft.md`: **移动端原生级 H5 工艺与双壳层架构规范** — 彻底消灭“PC 硬塞手机壳”；涵盖 Pre-Code 双端组件替换契约表、6 大产品原型移动端语法、375/390px 量化底线（3–5 底栏封顶、44px 热区、16px 输入框、`100svh`/`100dvh`、反卡片套娃、禁双吸底）与中国 H5/微信 WebView 生存工程。
- `scripts/layout_validator.py`: **Playwright 真实渲染桌面+移动端三视口 Fail-Closed 体检器** — 支持 `--mobile` 同时实测 `1440×900`、`390×844` 与 `375×667`：自动拦截横向溢出与 `overflow-x: hidden` 掩盖、按钮溢出/异常换行、破损 `?`/`\uFFFD` 图标、QA 控件外露、底栏 >5 项与双吸底碰撞、首屏重复主 CTA、三层套娃卡片、`<16px` 输入框、`100vh` 陷阱与桌面实体滚动条。
- `references/dashboard-craft.md`: **高审美 Dashboard 工艺与 15 套平权表现力流派** — `A00` 第一性原理原创优先 + `70/30` 基因混血 + 15 套平权材质/排版/暗夜流派（`A01–A15`，强制反默认毛玻璃门禁）、非对称 Bento 比例与定制数据原语。
- `references/tactile-motion-engine.md`: **3 层物理动效引擎与 Gate 2.5 招牌亮点独立精雕循环** — 四态可打断状态机（触发→物理过渡→完成→打断撤销）、L1/L2/L3 渲染预算，以及面向小白的「可视化动态图鉴选点 + A/B 同轴盲选 + ①②③ 编号标注与感官引导多轮迭代（v1→vN）」。
- `references/design-vocabulary.md`: **反向设计术语词典（VibeCoding 术语 Skill）** — 将日常口语/模糊体感（如“空气感卡片”“去厚重阴影”“别用传统柱图”）一步翻译为精确设计工程术语，并提供 `distill / bolder / quieter / polish` 单步导演调优动词。
- `references/review-canvas-protocol.md`: **视觉评审画板与 Copy-on-Write 按页锁定迭代协议** — `.redesign-board/` 目录隔离规范、`board-config.json` / `manifest.json` / `user-feedback.json` 契约、交互原型双层批注协议、按页锁定继承规则与共享样式漂移预警。
- `scripts/review_board.py`: **零依赖 Python 标准库本地评审画板服务** — 支持 `--init`（自动写入 `.gitignore`）、本地 `127.0.0.1` 实时画板与批注落盘、`--export-static` 导出单文件离线快照。
- `assets/review-board.html`: **零构建单文件视觉评审画板前端** — 页面逻辑拓扑、无限画布缩放平移、`v1..vN` 版本切换、新旧分屏、卷帘对比、交互原型桌面/H5 双视口实时双层批注（`V`/`P`/`B`）与一键复制按页锁定迭代指令。
- `references/clean-slate-rebuild.md`: **Mode B 零参考全量从零重构模式** — 视觉隔离防锚定协议（Visual Quarantine）、无头内容与能力纯文本剥离清单、Day-0 全新产品设计流与反锚定自检门禁。
- `references/live-browser-capture.md`: **Step -1 代码摸底 + 多角色全状态实景采图与改后验收门禁** — 只读扫描路由与多身份工作台、锁定 `1440×900` 采图与渲染探针，以及改后回归验收清单。
- `references/product-interrogation.md`: **Step 0 目的调研与交互逻辑硬门禁** — 只问目的不问设计、识别低质量 AI 旧骨架、严禁同功能双按钮、知识库全页精读、有状态面包屑返回与 1,000+ 规模原则。
- `references/master-archetypes.md`: **Step 2 零参考图 9 分引擎（5 大工艺原型 + 三端分层）** — 产品读题与基因分流，涵盖 Precision Workbench / Editorial Studio / Analytical Clarity / Editorial Showcase / Commercial Visual Studio。
- `references/director-visual-tension.md`: **Step 2.1 导演级视觉张力与破格构图法则** — 反差即情绪公理、暗部锚定光与主动负空间、8:1–10:1 瑞士海报极端字号比、6 大非传统首屏构图原型、压缩—释放剪辑节奏与去说明书腔收口（严防过度约束）。
- `references/signature-craft-and-delight.md`: **Step 2.2 设计理念、情绪曲线与招牌小巧思** — Interaction Thesis、情绪曲线与唯一高潮点（One Engineered Peak）、首屏独立先审门禁（Hero-First Gate）与 1–2 个专属招牌小巧思。
- `references/interaction-engineering.md`: **Step 2.3 四层交互工程架构** — 隐形交互细节铁律、滚动/FLIP 空间连续性、物理手势与组件 10 态完整状态机、开源商业交互原语选型映射表。
- `references/design-system-spec.md`: **Step 2.4 设计语言具象化（5 大风格旋钮 + `DESIGN.md` + 独立视觉标本页 `preview.html`）** — 开工前先声明 5 个风格旋钮并产出独立可交互的色板/字阶/按钮态标本页，让正式产品页保持 100% 沉浸纯粹。
- `references/visual-asset-pipeline.md`: **Step 2.5 全站 7 层视觉数字资产总控管线** — Visual Asset Manifest 先行门禁、角色分级资产预算、图文融合安全裁切与商用安全中文字体矩阵。
- `references/icon-and-svg-system.md`: **从零原创图标库 & 双主题微缩 UI 插画（Spot SVG）系统** — 8 种商业图标风格、透明挖空与 `--il-*` 双主题变量契约。
- `references/brand-motion-and-3d.md`: **品牌 Logo 工艺、Logo/商业动效与轻量 3D 视效** — Logo 单色剪影与 16px 测试、商业动效与轻量 3D 预算。
- `references/anti-slop-floor.md`: **三层反 AI 味门禁（Floor / Reflex / Finish）** — 区分不可妥协的工程底线与按风格旋钮/频率裁决的可豁免条件反射，杜绝 Anti-Slop Slop。
- `references/craft-and-states.md`: 原生桌面壳层与可折叠侧栏细节、`0ms` 高频键盘流、`scale(0.96)` 入场物理、`⌘K` 命令面板规范。
- `scripts/slop_audit.py`: 支持三层门禁、频率阈值与 `<!-- arch-waive -->` 局部豁免的自动扫雷脚本。
- `scripts/asset_audit.py`: 视觉资产自动化校验脚本。

## Workflow Steps

### -1 / 0-CS. 模式分流与前置采集（→ Gate 1 强制停顿）

- **Mode A（默认）**：读取 `references/live-browser-capture.md`、`references/product-interrogation.md`、`references/design-vocabulary.md` 与 `references/review-canvas-protocol.md`，只读摸底路由/角色 → 经用户确认后锁定 `1440×900` 实景采图并初始化 `.redesign-board/versions/v1/` → 写入 AI 缺陷红标并启动评审画板 → **到达 Gate 1，停下等用户确认**。
- **Mode B（零参考重构）**：读取 `references/clean-slate-rebuild.md` 与 `references/design-vocabulary.md`，执行视觉隔离防锚定，只读提取纯文本《无头内容与能力清单》 → **到达 Gate 1，停下等用户确认**。

### 2 – 3. 设计理念、独立规范标本页与评审画板多轮迭代（→ Gate 2 强制停顿，严禁改 `src/`）

按需读取 `references/master-archetypes.md`、`references/dashboard-craft.md`、`references/mobile-h5-craft.md`、`references/design-vocabulary.md`、`references/director-visual-tension.md`、`references/signature-craft-and-delight.md`、`references/interaction-engineering.md`、`references/design-system-spec.md`、`references/visual-asset-pipeline.md`、`references/anti-slop-floor.md`、`references/craft-and-states.md` 与 `references/review-canvas-protocol.md`：
1. 若涉及仪表盘/概览页，先依据 `references/dashboard-craft.md` 执行 `A00` 原创优先 / `70/30` 混血 / 15 套平权流派路由（禁用默认毛玻璃），按 `references/design-system-spec.md` 执行品牌色 OKLCH 受约束映射与 APCA 对比度校验。
2. 若项目含移动端/H5，**动笔写代码前必须先依据 `references/mobile-h5-craft.md` 输出《Desktop ↔ Mobile 组件替换契约表》**（锁定 3–5 项底栏、首屏唯一主 CTA、弹窗→抽屉映射、反套娃层级与去 QA 控件污染）。
3. 确立首屏导演级视觉张力、Interaction Thesis、情绪曲线、唯一高潮点（Peak）与 1–2 个招牌小巧思。
4. 声明 5 个风格旋钮，输出两层 `DESIGN.md` 与独立的 **视觉规范标本页（`design-specimen.html`）**。
5. 构建 **全细节可交互的独立 HTML 演示原型（`preview-demo.html`）**，通过 `slop_audit.py`、`asset_audit.py` 以及 **`python3 scripts/layout_validator.py preview-demo.html --mobile`**（桌面 `1440×900` + 移动端 `390×844` & `375×667` 三视口 Fail-Closed 门禁，0 ERROR 后才允许进入下一步）。
6. 将新版截屏/原型与 AI 设计意图标写入 `.redesign-board/versions/v2/` 并启动本地评审画板（`python3 scripts/review_board.py --dir .redesign-board`）；若用户在画板中提交了 `user-feedback.json`，严格按 **Copy-on-Write 按页锁定协议** 生成 `v3`/`v4`/`v5`。
7. **到达 Gate 2，强制停下向用户展示评审画板、`design-specimen.html` 与 `preview-demo.html`**——严禁提前修改任何 `src/` 正式业务代码。

### 4 – 5. 获用户明示定稿后：正式源码落地与实景验收（Gate 3）

仅在用户明确回复确认定稿后执行：
- 若当前为云端只读助手：将涉及 GitHub 提交的文件上传至 Google 云盘并输出结构化本地 AI 执行指令与改后实景验收门禁。
- 若当前为本地编码 AI：按定稿方案与评审画板最终版（`vN`）分波次重构 `src/` 前端表现层（严格保护 API / 鉴权 / 数据契约 / 测试），依次运行 `slop_audit.py`、`asset_audit.py`、`layout_validator.py --mobile`、构建、契约核验、单测与 `1440×900` + `390×844` / `375×667` 实景回归验收后汇报。
