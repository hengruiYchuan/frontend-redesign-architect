# Design Engineering Craft, Motion, States & React Bits Handoff

决定页面从 7 分跳到 9 分的不是堆砌装饰，而是「原生桌面软件般的壳层秩序」「上手操作时的跟手感」「极端数据下的稳健度」，以及落地代码里恰到好处的微交互。

## 1. 动效与响应手感 (Motion Craft)

- **高频键盘操作零动画**: `J / K` 切换列表项、Tab 焦点移动等高频重复动作必须 `0ms` 即时响应，绝不加过渡延迟。
- **绝不凭空闪现 (Nothing Appears From Nothing)**: 浮层、命令面板 (`⌘K`)、弹窗入场从 `scale(0.96)` 与 `opacity: 0` 起步（而非 `scale(0)`），并尽量靠近触发源展开；退场比入场更快更轻。
- **克制时长与曲线**: 普通 UI 反馈(按钮、筛选切换、浮层显现)控制在 `140ms–200ms`; 抽屉与命令面板控制在 `200ms–280ms`。统一使用强减速曲线 `cubic-bezier(0.22, 1, 0.36, 1)` 或 `ease-out`，严禁使用起步迟钝的 `ease-in`。
- **动态元素优先用 transition**: 列表增删、提示条、悬浮保存条使用可随时打断的 CSS `transition` 而非 `@keyframes`，避免用户快速反悔时生硬跳帧。
- **微妙按压反馈**: 关键主按钮增加 `active:scale-[0.985]` 的微幅物理按压反馈。

## 2. 排版、壳层与光学细节 (Optical & Shell Craft)

- **原生软件感壳层**: 高频工具优先采用 Linear / macOS 风格的「倒 L 型外壳」：柔和外底托起圆角主舞台，左侧导航保持轻盈克制，避免厚重的顶部彩色 Banner。
- **等宽数字对齐**: 所有评分、计数、百分比、金额、日期与快捷键徽标强制启用 `font-variant-numeric: tabular-nums`。
- **键盘快捷键微件 (`kbd`)**: 快捷键提示采用精致的微立体键帽样式（`1px` 极细边框 + 底部 `1px` 阴影），不抢正文焦点。
- **光学对齐**: 图标与文字并排时匹配笔画粗细，必要时做 `±1px` 垂直微调，并保持页面主纵轴齐平。
- **阅读行宽与底部安全留白**: 长文精读区与 Markdown 成品画布的正文最大宽度控制在 `60ch–66ch`；滚动区底部保留 `pb-16` 以上留白，侧栏底部 Dock 保留安全底距避让开发工具角标。

## 3. 全状态韧性 (All States Designed)

- **四态意识**: 同时覆盖 **Normal(常规)**、**Empty(空态)**、**Dense(高密度/超长标题)** 与 **Error/Limit(上限或未配置态)**。
- **原型可切态与真交互**: HTML 原型内置一键切换「常规 / 空态」，以及高频工作台必备的真实 `⌘K` 命令面板与键盘导航，验证无数据时页面依然体面且给出清晰下一步出口。

## 4. React Bits 动效组件选型准则 (供本地 AI 落地指令使用)

在原型定稿后编写发给本地编程 AI(React / Next.js + Tailwind)的改造指令时，可按需精准引入 **React Bits (`reactbits.dev`)** 官方免费组件(通过 `shadcn` 注册表直接安装 `.tsx` 源码，无黑盒依赖):

- **克制原则**: 整个应用只选 **1-2 个** 真正提升手感的组件，牢记「安静的精密感常常胜过花哨动画」。严禁给每个列表项和背景都加炫酷动效。
- **推荐工作台场景选型**:
  - 关键统计数字平滑跳动: `npx shadcn@latest add https://reactbits.dev/r/CountUp-TS-TW.json`
  - 仅在主焦点卡/空态引导卡克制使用的鼠标柔光: `npx shadcn@latest add https://reactbits.dev/r/SpotlightCard-TS-TW.json`
  - 仅在品牌空态/启动欢迎页使用的文字显现: `npx shadcn@latest add https://reactbits.dev/r/BlurText-TS-TW.json`
- **落地前检查**: 提醒本地 AI 安装后确认符合 `prefers-reduced-motion: reduce` 且不拖慢列表滚动帧率。
