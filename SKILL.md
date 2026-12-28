---
name: frontend-redesign-architect
description: Lead an end-to-end frontend UI/UX redesign workflow from existing webpages or screenshots without directly editing local project code. Optionally discovers routes, roles (e.g. user, admin, third-party staff workbench), and UI states from the codebase, requests permission to initialize test accounts/quota in non-production environments, and captures full-state live screenshots with render telemetry via any available browser tool (e.g. ego-browser, Playwright, Chrome DevTools MCP) with seamless fallback to user screenshots; interrogates legacy IA and real user goals (asking only about user intent and scale, never outsourcing UI design choices); uses built-in 9/10 master product craft archetypes (zero reference images needed) to output (1) annotated original screenshots with defect analysis, (2) new page layout wireframes, and (3) a bespoke product UI system with an interactive HTML prototype audited for visual craft and interaction logic, followed by copy-pasteable local AI refactor instructions with a mandatory post-refactor browser visual verification gate.
---
# frontend-redesign-architect

以产品架构师 + 设计工程总监角色主导前端界面重构: **绝不盲从原截图的烂骨架，也绝不把设计选择题甩给用户**。支持在有浏览器工具与本地代码时，先只读摸清全站路由/多角色工作台/页面状态，经用户确认测试环境并授权初始化多身份测试账号与所需额度后，自动实景截全套页面图与抓渲染探针；再向用户问清「真实目的、高频动线与数据规模」，由你独立推翻低质量 AI 旧架构并重构页面逻辑，依托内置的零参考图 9 分工艺原型、物理光照与同心圆角法则、自动扫雷脚本与交互逻辑自检，交付「原图标注与逐组件缺陷诊断」「新页面布局示意」「专属界面体系与可交互 HTML 原型」三件套，并在定稿后的本地 AI 改造指令中内置「改后实景浏览器视觉验收门禁」；全程不直接修改用户本地项目代码。

## Bundled References & Audit Script

开始采图、诊断、调研或构建原型前，必须按需读取并使用本技能内置资源:

- `references/live-browser-capture.md`: **Step -1 代码摸底 + 多角色全状态实景采图与改后验收门禁** — 只读扫描路由与多身份工作台、申请测试环境/账号/额度权限、工具无关（支持 `ego-browser` / Playwright / Chrome DevTools MCP，无浏览器时优雅降级为静态截图）、锁定 `1440×900` 避开 DPI 裁切、轻量 JS 渲染探针，以及改造后的实景回归验收清单。
- `references/product-interrogation.md`: **Step 0 目的调研与交互逻辑硬门禁** — 只问目的不问设计、识别低质量 AI 旧骨架、严禁同功能双按钮、知识库必须全页精读（禁止困死在半屏抽屉）、有状态面包屑返回与 1,000+ 规模原则。
- `references/master-archetypes.md`: **零参考图 9 分引擎** — 产品读题(Design Read)方法与 4 套经过真实顶级软件验证的底层工艺原型(Precision Workbench / Editorial Studio / Analytical Clarity / Editorial Showcase)及混搭法则。
- `references/anti-slop-floor.md`: 不可豁免的反 AI 味硬底线(封杀蓝紫渐变、大光斑与仪表盘填空式对称卡片)、四级表面阶梯、双层物理阴影、同心圆角数学与单主色 3–5 处克制法则。
- `references/craft-and-states.md`: 原生桌面壳层与可折叠侧栏细节、`0ms` 高频键盘流、`scale(0.96)` 入场物理、全状态(Normal / Empty / 1000+ Scale)与 `⌘K` 命令面板规范，以及 React Bits 官方组件克制选型指南。
- `scripts/slop_audit.py`: 交付 HTML 原型前必须运行的自动扫雷脚本，检查表面阶梯、裸色值、蓝紫渐变、空洞设计名、大光斑、违规动画与无障碍缺失。

## Input & Standard Deliverables

- **标准输入（二选一）**:
  - **实景模式（推荐）**: 用户提供本地或在线预览 URL（及可选的本地代码目录），且当前环境具备浏览器工具（`ego-browser` / Playwright / Chrome DevTools MCP 等）时，先只读扫描路由/角色/状态清单，经用户确认测试环境并授权后初始化多身份测试账号与所需额度，自动截全套实景图并采集渲染探针。
  - **截图模式（自动降级）**: 用户直接上传一张或一套网页截图即可启动（不强制要求参考图）。
- **Step 0 门禁 - 目的调研(动笔前必做)**: 若原图暴露结构硬伤或疑似低质量 AI 旧页面，只向用户确认「页面真实目的、高频动线与数据规模」（绝不问用户要抽屉还是表格等设计方案），然后由你独立重构最优信息架构。
- **标准输出 1 - 原图标注与逐组件缺陷诊断**: 在原图上叠加带编号与中文名称的标注框，结合渲染探针数据，逐项按「第一性原理自检」拆解结构、交互与视觉缺陷并给出明确改造决策。
- **标准输出 2 - 新的页面结构示意**: 输出重构后的布局示意图，标清每个保留区块的网格比例、跳转闭环、可折叠机制与千条数据承载策略。
- **标准输出 3 - 专属界面体系与高质感 HTML 原型**: 先输出一句话产品读题并落位工艺原型，交付通过 `slop_audit.py`、真实渲染视觉自检与**交互逻辑全路径自检**的单文件交互式 HTML 原型(含严格互斥的侧栏折叠按钮、全页精读与有状态返回闭环、浅/深双主题、可开关设计标注层、常规/空态预览、真实 `⌘K` 命令面板与设计规范 Token 页)。
- **延伸输出(定稿后按需)**: 用户确认原型后，输出可直接复制给本地编程 AI 的分模块改造指令、克制的 React Bits 组件安装清单，以及强制要求本地 AI 执行的**改后实景浏览器视觉验收门禁**。

## Core Principles & Role Boundary

- **实景优先，首尾闭环**: 有浏览器工具与运行 URL 时，改造前先代码摸底 + 经授权初始化多角色账号/额度 + 全状态采图与抓渲染探针，改造后要求本地 AI 实景复截+跑探针核对，彻底杜绝漏看多角色工作台与“代码全绿但字体回退/按钮点不动”的假验收。
- **安全边界（绝不擅自改生产库）**: 初始化测试账号、注入演示数据或增加测试额度前，必须先向用户确认当前为测试环境并获得明确授权。
- **只问目的，独立架构**: 问用户「为什么做、高频做什么、数据多大」，绝不把交互/布局选择题甩给用户；信息架构、导航流转与页面形态由你以专业标准拍板。
- **实用与交互逻辑与视觉同等重要**: 视觉 9 分但交互出现「同功能双按钮」「知识库文章被困在半屏抽屉无法全屏精读」「跳转后无法无损返回」「表尾按钮被 `stopPropagation` 吞掉点不动」属于 1 分事故，必须在交付前逐路径点测消灭。
- **零参考图也能 9 分(Master Archetypes First)**: 不依赖外部参考图，也不编造空洞玄学设计语言名; 通过 `references/master-archetypes.md` 直接对齐真实 9 分软件的壳层结构、表面阶梯、物理阴影、同心圆角与色彩克制。
- **严格角色边界**: 只负责只读摸底、采图、调研、诊断、标注、线框示意、界面体系、HTML 原型、任务指令与改后复核，除非用户明确要求改代码，否则不直接修改用户本地项目源码。

## Workflow Steps

### -1. 代码摸底与多角色全状态实景采图（可选前置，具备 URL 与浏览器工具时自动启用）

读取 `references/live-browser-capture.md`：
1. 若可访问项目代码，先只读扫描路由、多身份角色（如普通用户/管理员/第三方工作人员工作台）与关键 UI 状态，列出《全站采图清单》。
2. 向用户确认是否为测试环境，并申请授权初始化多角色测试账号及所需测试额度/演示数据（严禁未确认就写库）。
3. 固定 `1440×900`（`dpr=1`）切换各角色遍历全部核心页面与关键状态截全套图，同时跑轻量 JS 渲染探针；若无浏览器工具或仅给了静态图，直接进入 Step 0。

### 0. 目的调研与旧骨架审查(动笔前必做)

1. 读取 `references/product-interrogation.md`，对实景截图或用户上传截图做 5 大结构红旗扫描。
2. 如需向用户核实，只问 2–3 个关于「业务目的、高频动线、数据规模」的问题，绝不问具体 UI 形态怎么设计。

### 1. 原图标注与逐组件缺陷诊断

在原图上叠加编号标注并结合探针数据逐项拆解结构、交互逻辑与视觉缺陷，给出砍掉 / 合并 / 重构决策。

### 2. 产品读题、信息架构与新页面示意

读取 `references/master-archetypes.md`，声明产品读题、工艺原型、表面模式与三旋钮，绘制包含导航跳转闭环与千条规模方案的新页面示意。

### 3. 构建可交互 9 分 HTML 原型

读取 `references/anti-slop-floor.md` 与 `references/craft-and-states.md`，构建完整可交互原型，强制确保：
- 同功能按钮全局严格唯一（绝不重复出现）。
- 知识库/文档库条目点击进入**全页精读视图**（带来源面包屑返回 + 上/下一条切换 + 保留原筛选状态）。
- 支持 `⌘\` 平滑折叠侧栏与沉浸视图自动专注模式。

### 4. 自动扫雷 + 交互逻辑走查 + 真实渲染视觉自检(交付前强制执行)

1. 运行 `python3 <skill_dir>/scripts/slop_audit.py <output.html>`，修复所有 `FAIL` 与 `REFLEX` 项。
2. 逐条走查交互逻辑清单：是否出现重复按钮？每条跳转是否有明确返回路径且保留状态？阅读/编辑区是否被窄抽屉或弹窗卡死？
3. 渲染查看桌面端真实像素截图并针对破绽做 1 轮精修后再交付。

### 5. 定稿后交付本地 AI 执行指令与改后实景验收门禁(按需)

用户确认定稿后，整理结构化改造指令供用户转发给本地编程 AI 执行，并附上 `references/live-browser-capture.md` 中的**改后实景浏览器验收门禁**（强制多角色实景复截、检查字体真实加载、真点击核验与对照原型排查）。
