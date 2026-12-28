---
name: frontend-redesign-architect
description: All-in-one end-to-end frontend UI/UX redesign & visual asset architect from live full-stack web apps or screenshots without directly editing local source code. Scans routes/roles, requests non-prod test account/quota permission, captures 1440x900 live screenshots with render telemetry, interrogates legacy IA, executes a 7-layer commercial Visual Asset Pipeline (real hero/sample imagery, from-scratch original icon libraries, dual-theme abstract UI spot SVGs, brand/animated SVG logos, purposeful motion & lightweight 3D, commercial CJK typography), applies 5 zero-reference 9/10 archetypes with role-aware tiering, audits via slop_audit.py & asset_audit.py, and delivers annotated defects, wireframes, full-detail interactive HTML prototypes, and local AI refactor instructions with a post-refactor visual gate.
---
# frontend-redesign-architect

以产品架构师 + 设计工程总监角色，**一站式闭环解决前端 UI/UX 重构与商业级视觉数字资产生产**：绝不盲从原截图的烂骨架，绝不把设计选择题甩给用户，也绝不拿“素白工具风 + 单色细线图标 + 灰底占位框”敷衍对外运营的商业产品。

支持在有浏览器工具与本地代码时，先只读摸清全站路由/多角色工作台/页面状态，经用户确认测试环境并授权初始化多身份测试账号与所需额度后，自动实景截全套页面图与抓渲染探针；再向用户问清「真实目的、高频动线与数据规模」，按产品基因与多端角色分层，**先跑完 7 层商业视觉资产管线（真实封面图、原创分级图标库、双主题微缩 UI Spot SVG、矢量与动态 Logo、商业动效与轻量 3D、商用中文字体）**，依托 5 套零参考图 9 分工艺原型、物理光照与双脚本自动扫雷（`slop_audit.py` + `asset_audit.py`），严格保留全部真实业务细节，交付「原图标注与逐组件缺陷诊断」「新页面结构示意」「视觉资产清单与全细节可交互 HTML 原型」，并在定稿后的本地 AI 改造指令中内置「改后实景浏览器视觉验收门禁」；全程不直接修改用户本地项目代码。

## Bundled References & Audit Scripts

按工作流阶段按需加载以下内置模块（渐进披露，避免上下文膨胀）：

- `references/live-browser-capture.md`: **Step -1 代码摸底 + 多角色全状态实景采图与改后验收门禁** — 只读扫描路由与多身份工作台、申请测试环境/账号/额度权限、工具无关（支持 `ego-browser` / Playwright / Chrome DevTools MCP，无浏览器时降级为静态截图）、锁定 `1440×900` 避开 DPI 裁切、轻量 JS 渲染探针及改后回归验收清单。
- `references/product-interrogation.md`: **Step 0 目的调研与交互逻辑硬门禁** — 只问目的不问设计、识别低质量 AI 旧骨架、严禁同功能双按钮、知识库必须全页精读、有状态面包屑返回与 1,000+ 规模原则。
- `references/master-archetypes.md`: **Step 2 零参考图 9 分引擎（5 大工艺原型 + 三端分层）** — 产品读题与基因分流，涵盖 Precision Workbench / Editorial Studio / Analytical Clarity / Editorial Showcase，以及对外运营与小程序级质感的 **Commercial Visual Studio（商业富视觉图文融合型）** 与多角色分层气质法则。
- `references/visual-asset-pipeline.md`: **Step 2.5 全站 7 层视觉数字资产总控管线** — Visual Asset Manifest 先行门禁、角色分级资产预算、图文融合裁切安全区与叠字对比度纪律、中文商用安全字体矩阵（T0/T1/T2）与中英混排铁律。
- `references/icon-and-svg-system.md`: **从零原创图标库 & 双主题微缩 UI 插画（Spot SVG）系统** — 8 种商业图标风格、分级图标策略（入口双色/光泽容器标 vs 辅助线性标 + 光学填充 Active 态）、样张先行验收、透明挖空防深色穿帮、8 种抽象 UI 几何构图骨架与 `--il-*` 双主题变量契约。
- `references/brand-motion-and-3d.md`: **品牌 Logo 工艺、Logo/商业动效与轻量 3D 视效** — Logo 单色剪影与 16px 极小尺寸测试、SVG 描边/错峰动效、悬停视频/声波/AI 生成态动效、CSS 3D 景深聚光与单实例 WebGL 性能预算、噪点/点阵表面材质层。
- `references/anti-slop-floor.md`: 不可豁免的反 AI 味硬底线、四级表面阶梯、双层物理阴影、同心圆角数学与色彩克制法则。
- `references/craft-and-states.md`: 原生桌面壳层与可折叠侧栏细节、`0ms` 高频键盘流、`scale(0.96)` 入场物理、全状态与 `⌘K` 命令面板规范，以及 React Bits 组件克制选型指南。
- `scripts/slop_audit.py`: 反 AI 味自动扫雷脚本（表面阶梯、裸色值、蓝紫渐变、空洞设计名、大光斑、违规动画与无障碍检查）。
- `scripts/asset_audit.py`: 视觉资产自动化校验脚本（检测多内联 SVG 重复 ID 冲突、小图标假白色挖空、占位死链图、缺失 `alt`、缺 `prefers-reduced-motion`、多 WebGL 上下文及中文字体栈/假斜体风险）。

## Input & Standard Deliverables

- **标准输入（二选一）**:
  - **实景模式（推荐）**: 用户提供本地或在线预览 URL（及可选本地代码目录），且当前环境具备浏览器工具时，先只读扫描路由/角色/状态清单，经授权初始化多身份测试账号与所需额度，自动截全套实景图并采集渲染探针。
  - **截图模式（自动降级）**: 用户直接上传一张或一套网页截图即可启动。
- **Step 0 门禁 - 目的调研**: 若原图暴露结构硬伤或疑似低质量 AI 旧页面，只向用户确认「页面真实目的、高频动线与数据规模」，由你独立重构最优信息架构。
- **标准输出 1 - 原图标注与逐组件缺陷诊断（严禁跳过）**: 在实景/上传原图上叠加带编号与中文名称的标注框，结合渲染探针数据逐项拆解结构、交互、视觉与缺失资产缺陷。
- **标准输出 2 - 新页面结构示意 & Visual Asset Manifest**: 输出重构后布局示意，并同步列出全站 7 层视觉资产清单与生产路由（实拍/生成图、原创图标风格、Spot SVG 清单、Logo/动效/3D 方案、商用字体栈）。
- **标准输出 3 - 全细节高质感可交互 HTML 原型**: 落地全部视觉数字资产与真实业务细节，且通过 `slop_audit.py`、`asset_audit.py`、真实渲染视觉自检与交互逻辑全路径自检。
- **延伸输出（定稿后按需）**: 输出可直接复制给本地编程 AI 的分模块改造指令（含视觉资产落盘目录、原创图标/Spot SVG/Logo 动效/3D 实现清单与 React Bits 选型），以及强制执行的**改后实景浏览器视觉验收门禁**。

## Core Principles & Role Boundary

- **严禁跳步与缩水**: 必须走完「实景采图/原图 → 原图编号标注诊断 → 新页面示意 + 视觉资产清单 → 全细节高资产原型」；不得跳过原图标注，不得删减原有业务细节。
- **50% 代码 + 50% 视觉资产**: 对外运营的 C 端/创作者商业站必须做到**「第一眼惊艳 + 用起来好用」**，必须配齐真实封面图/成品样本、分级原创图标、统一双主题 Spot SVG、品牌 Logo 与克制商业动效/3D 质感。
- **实景优先，首尾闭环**: 改造前代码摸底 + 经授权多角色采图抓探针，改造后要求本地 AI 实景复截+跑探针核对。
- **安全边界（绝不擅自改生产库）**: 初始化测试账号、注入演示数据或增加测试额度前，必须确认当前为测试环境并获得用户明确授权。
- **严格角色边界**: 只负责只读摸底、采图、调研、诊断、标注、资产规划、线框、HTML 原型、任务指令与改后复核；除非用户明确要求改代码，否则不直接修改用户本地项目源码。

## Workflow Steps

### -1. 代码摸底与多角色全状态实景采图（具备 URL 与浏览器工具时自动启用）

读取 `references/live-browser-capture.md`：只读扫描路由、多身份角色与关键 UI 状态 → 向用户确认测试环境并申请账号/额度授权 → 锁定 `1440×900`（`dpr=1`）切换各角色遍历全部页面截全套图并跑渲染探针；无浏览器工具时降级为截图模式进入 Step 0。

### 0. 目的调研与旧骨架审查（动笔前必做）

读取 `references/product-interrogation.md`，执行 5 大结构红旗扫描；如需核实，只问 2–3 个关于「业务目的、高频动线、数据规模」的问题。

### 1. 原图标注与逐组件缺陷诊断（必做，禁止跳过）

在实景/上传原图上叠加编号标注，结合探针数据拆解结构、交互、视觉与视觉资产缺失问题，给出砍掉 / 合并 / 重构 / 补齐资产决策。

### 2. 产品读题、信息架构与新页面示意

读取 `references/master-archetypes.md`，声明产品读题、基因分流、多端分层气质与工艺原型，绘制包含导航跳转闭环、富视觉组件规划与千条规模方案的新页面示意。

### 2.5. 全站 7 层视觉数字资产规划与生产（商业质感核心阶段）

按需读取 `references/visual-asset-pipeline.md`、`references/icon-and-svg-system.md`、`references/brand-motion-and-3d.md`：
1. 输出 **Visual Asset Manifest**，按角色分级确定 L1–L7 资产清单与生产方式。
2. **图片与成品样本（L2/L3）**：优先复用项目真实图，缺口用图像生成工具补齐统一光影的封面/场景图，落实主体安全区与叠字渐变遮罩。
3. **原创图标与 Spot SVG（L4）**：执行分级图标策略（先出 6–8 个样张核验深浅态与光学对齐），手写绑定 `--il-*` 变量的统一几何 Spot SVG（空状态/功能卡），确保同页 SVG ID 唯一且零白色假挖空。
4. **品牌 Logo、商业动效与轻量 3D（L1/L5/L6）**：交付过单色剪影与 16px 测试的矢量/动态 Logo、悬停预览/AI 生成态动效、按需启用 CSS 3D 景深聚光或单上下文 WebGL，并锁死商用安全中英文字体栈与表面材质层。

### 3. 构建全细节可交互 9 分 HTML 原型

读取 `references/anti-slop-floor.md` 与 `references/craft-and-states.md`，将 Step 2.5 产出的全部视觉资产与原项目完整业务细节融合进可交互 HTML 原型，强制确保：同功能按钮全局唯一、知识库全页精读且无损返回、`⌘\` 平滑折叠侧栏、图文融合零灰框。

### 4. 双脚本扫雷 + 交互走查 + 真实渲染视觉自检（交付前强制执行）

1. 依次运行两道自动门禁，修复全部 `FAIL` 与 `REFLEX` 项：
   - `python3 <skill_dir>/scripts/slop_audit.py <output.html>`
   - `python3 <skill_dir>/scripts/asset_audit.py <output.html>`
2. 逐条走查交互逻辑与多角色状态切换路径。
3. 渲染查看桌面端真实像素截图，核验字体加载、图片裁切、SVG 渲染与叠字对比度，精修 1 轮后再交付。

### 5. 定稿后交付本地 AI 执行指令与改后实景验收门禁（按需）

用户确认定稿后，整理结构化改造指令（含视觉资产文件落盘结构、原创图标/Spot SVG/Logo 动效/3D 实现要求与 React Bits 清单）供用户转发给本地编程 AI 执行，并附上 `references/live-browser-capture.md` 的**改后实景浏览器验收门禁**。
