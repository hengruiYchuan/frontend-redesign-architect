# Anti-AI-Slop & Physical Craft Bar（三层门禁架构）

**核心原则（引自 `impeccable` & `hallmark`）**：
> **"The floor holds mechanics, not direction. The brief wins."**
> 底线只守工程力学、可用性与诚实度；审美方向由项目简报与 `DESIGN.md` 的 **5 个风格旋钮（Mode Dials）** 决定。本清单同时防止两种失败：一是「廉价 AI 模板味（蓝紫渐变、霓虹毛玻璃、假数据、盒中套盒）」，二是「反 AI 味矫枉过正导致的教条式干瘪极简（Anti-Slop Slop）」。

## Tier 1 — `FLOOR`（不可豁免工程与诚实度底线，零妥协）

1. **Token 单一真相**：所有颜色、表面阶梯、阴影与字体声明在 `:root` 与主题变量块中，不在正文散落裸 hex 色值。
2. **禁止无理由的 AI 蓝紫渐变套路**：禁止把默认蓝紫/靛蓝渐变（`#2563EB -> #4F46E5`、`from-blue-* to-purple/indigo-*`）作为无品牌依据的默认主色（若品牌本身为紫色/靛蓝，须在 `DESIGN.md` 声明并标注豁免）。
3. **高性能动效**：禁止 `transition: all`，禁止动画触发布局重排的属性（`width`/`height`/`top`/`left`）；仅动画合成层或轻量视觉属性（`transform`、`opacity`、`background-color`、`border-color`、`box-shadow`、`clip-path`、`filter`）。
4. **视口与横向溢出安全**：根容器使用 `overflow-x: clip` 而非 `100vw`；弹性网格轨道使用 `minmax(0, 1fr)` 与 `min-width: 0`，确保移动端与窄屏零裁切。
5. **无障碍与减弱动效**：每个可交互元素必须有即时可见的 `:focus-visible`；必须提供 `@media (prefers-reduced-motion: reduce)` 降级；纯图标按钮必须有 `aria-label`。
6. **诚实业务数据与可用控件**：禁止占位假词（`Elevate`, `Seamless`, `Acme`, `John Doe`）与捏造的假好评/假用户数；禁止死链接（`href="#"`）和空回调按钮。
7. **四级表面阶梯（Surface Ladder）**：至少定义 3–4 级语义表面 Token（底色 / 主舞台 / 次级面 / 交互态），靠明度与材质建立空间层次。

## Tier 2 — `REFLEX`（条件反射门：按 5 旋钮与频率裁决，支持带理由豁免）

以下特征**不是绝对禁令**，而是 AI 容易无脑滥用的条件反射。判断标准是**频率启发式（用 1 次是点睛，堆 12 次是 Slop）**与**是否匹配 `DESIGN.md` 的 5 个风格旋钮**；符合品牌气质时，可在 HTML 顶部用 `<!-- arch-waive REFLEX-XX: 理由 -->` 显式放行：

- **圆角语言（胶囊 `9999px` vs 柔和圆角 vs 硬直角）**：不全局禁用胶囊按钮或柔和圆角！只要遵守**角色分工与同心圆角数学**（`内圆角 = 外圆角 - 间距`），且与 `shape_language` 旋钮自洽即可。
- **标题局部强调（双色 / 斜体 / 混排）**：不全局禁止！品牌展示页里用主题强调色点亮 1 个核心关键词制造焦点完全成立；只在全页每个小标题都机械套用时才算 Slop。
- **卡片与定价区块形态**：不强行把所有卡片拍扁成细线表！根据 `layout_grammar` 决定用有层次的卡片、编辑栏还是价目单，避免的只是“卡片里再套三层重边框卡片”。
- **背景氛围光斑与毛玻璃**：日常高密度后台工作台避免 `blur(80px+)` 霓虹光斑；但在品牌暗房、影音产品或弹窗浮层中，克制的环境光与毛玻璃是合理材质。
- **元信息与文案习惯**：避免一行拼 4–5 个中点 `·` 的冗长元信息链，避免给每个普通标题都机械贴全大写英文 Eyebrow，避免空洞玄学设计词。

## Tier 3 — `FINISH`（光学抛光建议 — 永不阻塞交付）

- **双层物理阴影**：浅色模式用「极淡边界影 + 紧贴接触影 + 柔和环境影」；深色模式用「微弱描边 + 顶部 `1px` 内高光 + 底部深投影」。
- **媒介锐利内边**：图片/封面施加 `outline: 1px solid var(--media-outline); outline-offset: -1px;`。
- **排版微调**：数字与表格启用 `font-variant-numeric: tabular-nums`；大标题启用 `text-wrap: balance` 与适度负字距；正文与标点讲究呼吸感。
