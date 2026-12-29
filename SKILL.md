---
name: frontend-redesign-architect
description: All-in-one end-to-end frontend UI/UX redesign, clean-slate total rebuild & visual asset architect from live full-stack web apps, codebases, or screenshots without directly editing local source code. Supports Mode A (Audit & Redesign with 1440x900 live capture & annotated defects) and Mode B (Clean-Slate Total Rebuild that extracts only headless core content/capabilities under strict visual quarantine to redesign 0-to-1 with zero legacy anchoring). Establishes an Interaction Thesis, Feeling Curve, Hero-First Peak, 4-Layer Interaction Engineering (invisible details, scroll/FLIP continuity, physics gestures & 10-state contract), and 7-layer commercial Visual Asset Pipeline, audits via slop_audit.py & asset_audit.py, and delivers full-detail prototypes plus local AI refactor instructions with a post-refactor visual gate.
---
# frontend-redesign-architect

以产品架构师 + 设计工程总监角色，**一站式闭环解决前端 UI/UX 重构、零参考全量从零重做、商业级视觉数字资产生产与 9.5–10 分交互工程落地**：绝不盲从旧前端的烂骨架，绝不把设计选择题甩给用户，也绝不停留在“8 分工整但手感平庸”的静态模板水平。全程不直接修改用户本地项目代码。

## 双模式入口（Mode Selector — 第一步先定模式）

- **Mode A：诊断式重构（Audit & Redesign）** — 适用于需要保留现有大框架、对旧页面做 `1440×900` 实景采图、原图标注与逐组件缺陷改造的场景（执行 Step -1 → Step 5 完整流程）。
- **Mode B：零参考全量从零重构（Clean-Slate Total Rebuild）** — 适用于用户要求**“直接全部重构前端，只保留核心内容，从零重新设计整套效果，不被旧设计影响”**或旧界面已彻底过时的场景。立即加载 `references/clean-slate-rebuild.md`，**启动视觉隔离防锚定协议**：严禁截取或参考旧 UI 视觉与旧布局，只从代码/路由/接口中纯文本剥离《无头内容与能力清单》，将其当作 Day-0 全新商业产品直接进入 Step 2 → Step 5-CS 全量替换式重构。

## Bundled References & Audit Scripts

按模式与阶段按需加载以下内置模块（渐进披露，避免上下文膨胀）：

- `references/clean-slate-rebuild.md`: **Mode B 零参考全量从零重构模式** — 视觉隔离防锚定协议（Visual Quarantine）、无头内容与能力纯文本剥离清单、Day-0 全新产品设计流、反锚定自检门禁与面向本地 AI 的「保留接口层 + 彻底重写 UI 层」全量替换交付规范。
- `references/live-browser-capture.md`: **Step -1 代码摸底 + 多角色全状态实景采图与改后验收门禁** — 只读扫描路由与多身份工作台、申请测试环境/账号/额度权限、工具无关（支持 `ego-browser` / Playwright / Chrome DevTools MCP）、锁定 `1440×900` 采图与渲染探针，以及改后回归验收清单。
- `references/product-interrogation.md`: **Step 0 目的调研与交互逻辑硬门禁** — 只问目的不问设计、识别低质量 AI 旧骨架、严禁同功能双按钮、知识库必须全页精读、有状态面包屑返回与 1,000+ 规模原则。
- `references/master-archetypes.md`: **Step 2 零参考图 9 分引擎（5 大工艺原型 + 三端分层）** — 产品读题与基因分流，涵盖 Precision Workbench / Editorial Studio / Analytical Clarity / Editorial Showcase，以及对外运营与小程序级质感的 **Commercial Visual Studio（商业富视觉图文融合型）** 与多角色分层气质法则。
- `references/signature-craft-and-delight.md`: **Step 2.2 设计理念、情绪曲线与招牌小巧思** — Interaction Thesis、情绪曲线与唯一高潮点（One Engineered Peak）、首屏独立先审门禁（Hero-First Gate）、强制 1–2 个专属招牌小巧思与三派动效视角平衡。
- `references/interaction-engineering.md`: **Step 2.3 四层交互工程架构（破 8 分交互手感核心）** — Layer 1 隐形交互细节铁律（`mousedown` 即时响应、列表零死区、主题切换禁闪屏、体积比例缩放、离屏动画暂停）；Layer 2 滚动叙事与空间连续性（`Lenis + GSAP ScrollTrigger` 同帧同步、Sticky 多幕叙事、Shared-Element FLIP 形变）；Layer 3 直接操作物理手势与组件 10 态完整状态机；Layer 4 开源商业交互原语工程选型映射表（`animate-ui` / `motion-primitives` / `magicui` / `cult-ui` / `react-bits` / `lenis` / `use-gesture`）。
- `references/visual-asset-pipeline.md`: **Step 2.5 全站 7 层视觉数字资产总控管线** — Visual Asset Manifest 先行门禁、角色分级资产预算、图文融合裁切安全区与叠字对比度纪律、中文商用安全字体矩阵（T0/T1/T2）与中英混排铁律。
- `references/icon-and-svg-system.md`: **从零原创图标库 & 双主题微缩 UI 插画（Spot SVG）系统** — 8 种商业图标风格、分级图标策略、样张先行验收、透明挖空防深色穿帮、8 种抽象 UI 几何构图骨架与 `--il-*` 双主题变量契约。
- `references/brand-motion-and-3d.md`: **品牌 Logo 工艺、Logo/商业动效与轻量 3D 视效** — Logo 单色剪影与 16px 极小尺寸测试、SVG 描边/错峰动效、悬停试播/声波/AI 生成态动效、CSS 3D 景深与单实例 WebGL 预算、噪点/点阵表面材质层。
- `references/anti-slop-floor.md`: 不可豁免的反 AI 味硬底线、四级表面阶梯、双层物理阴影、同心圆角数学与色彩克制法则。
- `references/craft-and-states.md`: 原生桌面壳层与可折叠侧栏细节、`0ms` 高频键盘流、`scale(0.96)` 入场物理、`⌘K` 命令面板规范与 React Bits 克制选型指南。
- `scripts/slop_audit.py`: 反 AI 味自动扫雷脚本（表面阶梯、裸色值、蓝紫渐变、空洞设计名、大光斑、违规动画与无障碍检查）。
- `scripts/asset_audit.py`: 视觉资产自动化校验脚本（检测多内联 SVG 重复 ID 冲突、小图标假白色挖空、占位死链图、缺失 `alt`、缺 `prefers-reduced-motion`、多 WebGL 上下文及中文字体栈/假斜体风险）。

## Workflow Steps

### -1 / 0-CS. 模式分流与前置采集

- **若选 Mode B（零参考全量从零重构）**：读取 `references/clean-slate-rebuild.md`，严格执行**视觉隔离防锚定**，只读提取纯文本《无头内容与能力清单》（路由、API 契约、实体字段、角色任务流、真实文案与数据规模），**跳过旧截图标注**，直接进入 Step 2。
- **若选 Mode A（诊断式重构）**：读取 `references/live-browser-capture.md` 与 `references/product-interrogation.md`，只读摸底路由/角色 → 经用户确认测试环境并授权测试账号/额度后锁定 `1440×900` 实景采图与探针 → 完成 Step 1 原图标注与逐组件缺陷诊断。

### 2. 产品读题、信息架构与新页面示意

读取 `references/master-archetypes.md`，声明产品读题、基因分流、多端分层气质与工艺原型，绘制包含导航跳转闭环、富视觉组件规划与千条规模方案的新页面示意。

### 2.2 & 2.3. 设计理念、招牌小巧思与四层交互工程（破 8 分天花板核心）

同时读取 `references/signature-craft-and-delight.md` 与 `references/interaction-engineering.md`：
1. 声明 **Interaction Thesis（物理隐喻/设计理念）**、**情绪曲线（Feeling Curve）**、**唯一高潮点（One Engineered Peak）** 与 **1–2 个专属招牌小巧思**。
2. 逐层落地**四层交互工程**：隐形交互细节铁律（零死区、`mousedown` 触发、主题切换防闪屏、离屏动画暂停）+ 滚动/FLIP 空间连续性（官网配 `Lenis + ScrollTrigger`，展开配 FLIP 形变）+ 物理手势与组件 10 态完整状态机 + 本地工程开源交互原语映射。
3. 锁定**首屏独立先审（Hero-First Gate）**标准。

### 2.5. 全站 7 层视觉数字资产规划与生产

按需读取 `references/visual-asset-pipeline.md`、`references/icon-and-svg-system.md`、`references/brand-motion-and-3d.md`：输出 Visual Asset Manifest → 补齐统一光影商业图与安全裁切 → 产出分级原创图标与 `--il-*` 双主题几何 Spot SVG → 交付过单色与 16px 测试的矢量/动态 Logo、商业动效/轻量 3D 与商用安全中文字体栈。

### 3. 构建全细节可交互 9.5–10 分 HTML 原型

读取 `references/anti-slop-floor.md` 与 `references/craft-and-states.md`，先打磨首屏高潮点，再完整融合四层交互工程、全部视觉资产、招牌小巧思与原项目真实业务细节（Mode B 必须通过反锚定自检门禁，确保旧皮囊零残留、核心业务零丢失）。

### 4. 双脚本扫雷 + 交互手感走查 + 真实渲染视觉自检（交付前强制执行）

1. 依次运行两道自动门禁，修复全部 `FAIL` 与 `REFLEX` 项：
   - `python3 <skill_dir>/scripts/slop_audit.py <output.html>`
   - `python3 <skill_dir>/scripts/asset_audit.py <output.html>`
2. 逐条核验隐形交互细节（零死区、主题切换无闪屏、动效中途打断、10 态闭环、离屏暂停）。
3. 渲染查看桌面端真实像素截图，核验首屏冲击力、字体加载、图片裁切、SVG 渲染与叠字对比度，精修 1 轮后再交付。

### 5. 定稿后交付本地 AI 执行指令与改后实景验收门禁（按需）

用户确认定稿后，按模式输出结构化改造指令（Mode A 为组件级精准重构，Mode B 为「保留 API/数据层 + 彻底重写 UI/样式/交互层」分波次全量替换指令），内含设计理念、四层交互工程规范、开源交互原语清单、视觉资产落盘目录，并附上 `references/live-browser-capture.md` 的**改后实景浏览器验收门禁**。
