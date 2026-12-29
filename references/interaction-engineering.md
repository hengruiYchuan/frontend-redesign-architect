# 四层交互工程架构（Interaction Engineering：从 8 分微动效跨向 10 分商业手感）

点缀式的悬停变色、独立滑块或弹窗淡入只能做到 8 分。真正让人“一滑一按就觉得高级”的 9.5–10 分商业前端，核心在**交互工程（Interaction Engineering）**的四个深水层：隐形交互底线、滚动与空间连续性、物理手势与完整状态机、以及开源商业交互原语的工程化复用。

## Layer 1：隐形交互细节铁律（Invisible Details Checklist）

参考 Vercel 设计工程师 Rauno Freiberg《Web Interface Guidelines》与 Emil Kowalski 的设计工程规范，以下细节用户说不出名字，但一上手就能立刻感受到“顺手”还是“塑料”：

1. **即时触发与防误触**：
   - 下拉菜单、右键菜单与快捷弹层优先在 `mousedown` / `pointerdown` 触发打开（而非等松手的 `click`），消除肉眼可察觉的 80–120ms 滞后感。
   - 开关（Toggle / Switch）必须**即时生效**，不需要用户再点一次“保存”。
   - 表单与异步提交按钮在触发后立即进入禁用/加载态，防止重复请求；输入标签 `<label>` 必须与 `<input>` 绑定，点击标签自动聚焦输入框；表单支持 `Enter` 提交。
2. **零死区与事件隔离**：
   - 垂直/水平列表、导航菜单与工具栏按钮之间**严禁存在点击死区**（通过增加元素内边距 `padding` 而非裸露 `gap` 来保证鼠标扫过时连续命中）。
   - 所有装饰性光晕、背景网格、渐变遮罩与噪点层必须显式设置 `pointer-events: none`，绝不劫持点击或滚动事件。
   - 按钮、标签与可拖拽控件内部文字设置 `user-select: none`，防止快速连点或拖拽时误选中文本。
3. **体积成比例的物理缩放与克制原则**：
   - 动画幅度必须与元素体积成正比：按钮按压反馈只缩 `scale(0.96)`～`0.97`（严禁缩到 `0.8`）；弹窗/对话框入场从 `scale(0.88~0.94)` + `opacity: 0` 起步（严禁从 `0 → 1` 弹飞）。
   - **高频低新奇操作克制动效**：右键菜单、列表项高频增删、普通表格行悬停保持 `0ms` 或极轻退出动效，避免每次重复操作都在“看动画”。
   - **主题切换瞬时冻结过渡**：切换明暗主题时，临时挂起全局 CSS `transition`（1 帧后恢复），防止所有带 `transition: color/background` 的元素集体不同步闪屏。
4. **性能与跨输入设备护栏**：
   - 所有 `:hover` 视觉反馈包裹在 `@media (hover: hover) and (pointer: fine)` 内，防止触控设备点击后悬停态卡死。
   - 所有循环动画（Canvas 波形、粒子、WebGL、脉冲光晕）必须挂接 `IntersectionObserver`，离开视口自动暂停，回到视口自动恢复。
   - 只动画 GPU 合成层属性（`transform`、`opacity`、`clip-path`），严禁动画 `width`/`height`/`top`/`left`/`margin`。

## Layer 2：滚动叙事与空间连续性（Scroll Choreography & FLIP）

不要把长页面做成一块块彼此孤立的静态卡片，而要把滚轮变成**时间轴与摄影机**：

1. **平滑滚动与单循环同步**：
   - 品牌官网 / 商业展示页（C 端与营销页）推荐接入 `Lenis` 平滑滚动，保留浏览器原生 `position: sticky`、锚点跳转与无障碍能力；若同时使用 `GSAP ScrollTrigger`，**必须共享同一渲染循环**（关闭 Lenis `autoRaf`，由 `gsap.ticker` 统一驱动，避免双循环掉帧或延迟一帧）。
   - 高频后台工作台 / 数据表场景**禁用**惯性平滑滚动，保持原生干脆滚动手感。
2. **三大高质感滚动交互模式（按场景择一主用，禁止堆砌）**：
   - **Pinned Narrative Stage（固定舞台多幕叙事）**：左侧文字分幕滚动，右侧核心产品画布/波形/3D 视图 `position: sticky` 锁定并随滚动进度连续过渡状态。
   - **Scrubbed Kinetic Reveal（滚轮擦洗揭示）**：核心宣言文字逐词点亮（Kinetic Text Scrub）或 SVG 架构连线随滚动进度精确绘制（`stroke-dashoffset` 绑定滚动比）。
   - **Shared-Element FLIP Morphing（共享元素无缝形变）**：点击网格卡片展开详情/编辑器时，用 FLIP（`GSAP Flip` / `Motion layoutId` / `View Transitions API`）让原卡片位置与尺寸无缝平滑撑开成详情页，关闭时精准缩回原位，彻底消除页面瞬移割裂感。
3. **响应式与无障碍自动回滚**：
   - 所有复杂滚动与 3D 编排统一包裹在 `gsap.matchMedia()`（或等价条件控制器）中：桌面端完整运行，移动端自动降级为轻量过渡，`prefers-reduced-motion: reduce` 自动回滚为静态即时切换。

## Layer 3：直接操作手势与 10 态完整状态机（Direct Manipulation & 10-State Contract）

1. **直接操作优先于弹窗表单**：
   - 凡是涉及排序、对比、调节、抽屉展开、缩放预览的场景，优先支持**跟手拖拽与速度惯性**（结合 Pointer Events / `@use-gesture` 与弹簧物理求解器）：拖拽越界时呈现橡皮筋阻尼，松手时按初速度自然滑落回弹，且**任何动效播放途中再次点击/拖拽必须立刻无卡顿接管反向（Interruptible Spring）**。
2. **微交互四要素设计契约**：
   - 每一个核心交互点必须明确定义：`Trigger（触发条件）→ Rules（状态与边界规则）→ Feedback（视觉/动效/可选音频反馈）→ Loops & Modes（持续态、撤回态与重复使用模式）`。
3. **完整 10 种组件状态防“脏卫生间效应”**：
   - 交付交互原型与工程指令时，核心交互组件严禁只画“默认态”，必须定义并打通以下 10 态：
     `Default（默认）` / `Hover（悬停）` / `Focus-Visible（键盘聚焦环）` / `Active-Pressed（按压）` / `Loading-Skeleton（骨架/异步加载）` / `Optimistic-Pending（乐观更新中）` / `Success（成功确认，如 SVG 勾号描边）` / `Empty（无数据引导态，配双主题 Spot SVG）` / `Error-Recovery（错误提示与一键重试）` / `Disabled（禁用态 + 原因提示）`。

## Layer 4：开源商业交互原语映射表（面向本地编码 AI 的工程落地）

在给本地编码 AI 输出重构指令时，**禁止让 AI 用简陋手写 CSS 硬搓高级交互**，按场景直接指定成熟的开源设计工程原语：

| 交互需求 | 推荐开源项目 / 引擎 | 落地方式与选型理由 |
| :--- | :--- | :--- |
| 无头组件无缝加弹簧动效 | `imskyleen/animate-ui` | 直接替换 Radix UI / Base UI / React Aria 原语导入，不改业务结构即获完整交互动效 |
| 共享元素形变弹窗 / 文字动效 | `ibelick/motion-primitives` | 适合 MorphingDialog、TextRoll、聚光卡片等高质感精细原语 |
| 商业营销交互块与特效 | `magicuidesign/magicui` / `nolly-studio/cult-ui` / `DavidHDev/react-bits` | 均支持 shadcn Registry / `llms.txt` 或 MCP 直接检索安装，严控全页最多选用 2–3 个高价值组件 |
| 平滑滚动与滚动叙事 | `darkroomengineering/lenis` + `gsap`（ScrollTrigger / Flip） | 官网/展示页首选黄金搭档，支持时间轴精确擦洗与同帧同步 |
| 拖拽 / 捏合 / 物理手势 | `pmndrs/use-gesture` + `motion`（弹簧物理） | 同时支持 React 与 Vanilla JS，实现跟手阻尼与速度惯性 |
| 高频工作台交互基础设施 | `emilkowalski/vaul`（抽屉）/ `sonner`（轻提示）/ `pacocoursey/cmdk`（命令面板） | 业界公认的顶级手感组件，自带键盘流与物理手势细节 |
| 品牌官网 3D 滚动镜头 | `Three.js` + `GSAP ScrollTrigger` + `Lenis` | 单画布 WebGL 场景 + `MeshPhysicalMaterial` 材质，严控单页仅 1 个 WebGL 实例 |
