# Design System & Visual Specimen 规范（`DESIGN.md` + 独立标本页）

吸收 Google Stitch `DESIGN.md` 标准、`VoltAgent/awesome-design-md`、`iFurySt/DESIGN.md` 与 `AntonioCardenas/unmistakable` 的工程共识：**设计语言必须先具象化、再落到业务页面；但绝不把“设计规范抽屉”硬塞进正式产品的导航栏里破坏沉浸感。**

## 1. 五大风格旋钮（Mode Dials — 开工前先定调，取代全局死禁令）

不同品牌与访客模式（`Persuade` / `Operate` / `Read` / `Experience`）拥有截然不同的几何与色彩性格（如 ElevenLabs 强制 CTA 用 `9999px` 胶囊，Runway 用 `4px` 硬直角，Anthropic 用 `10px` 按钮配 `9999px` 导航胶囊）。开工前必须在 `DESIGN.md` 顶部声明以下 5 个旋钮，后续所有审计只校验**前后自洽**，不拿 A 品牌的洁癖去枪毙 B 品牌的张力：

1. **`color_posture`（色彩姿态）**：`Restrained`（克制单信号色） | `Committed`（明确主色锚定情绪焦点） | `Full-palette`（多色分工） | `Drenched`（大面积色彩浸染）
2. **`shape_language`（造型与圆角角色）**：`Sharp (0–4px)` | `Crisp (6–10px)` | `Soft-Tactile (10–16px)` | `Pill (9999px)` | `Role-Scoped Hybrid`（按控件角色分配，如容器 `12px` + 主 CTA 胶囊）
3. **`surface_mode`（表面与深度模型）**：`Tone-stepped flat`（纯明度阶梯） | `Hairline-editorial`（细线编辑风） | `Layered contact+ambient`（物理双层阴影） | `Glass/translucent`（通透浮层）
4. **`layout_grammar`（构图语法）**：`Full-bleed cinema`（全出血电影画幅） | `Editorial rhythm`（杂志错位节奏） | `Card-grid`（结构化卡片网格） | `Workbench split`（高密度分栏工作台）
5. **`motion_lens_weights`（三派动效权重）**：按场景分配 **Emil Kowalski**（极速克制 / 键盘操作 `0ms`）、**Jakub Krehel**（细腻产品抛光）、**Jhey Tompkins**（大胆表现力 / 滚动与物理高潮）的占比。

## 2. 两层 `DESIGN.md` 文档结构

- **Layer A — 精确 Token 层（YAML / CSS Custom Properties）**：用精确数值取代形容词（写 `1px solid rgba(255,255,255,0.08)`，不写“柔和细边框”），涵盖 `colors`、`typography`、`surfaces`、`radius`、`spacing`、`motion`。
- **Layer B — 8 段散文意图层**：
  1. `Visual Theme & Atmosphere`（气质北极星 + 5 个 Mode Dials 声明）
  2. `Color Palette & Roles`（每个色号的**功能角色**，防止装饰性滥用）
  3. `Typography Rules`（字体族、尺度阶梯、字重与字距）
  4. `Shapes & Geometry`（各角色圆角与同心圆角关系）
  5. `Elevation & Depth`（表面阶梯与阴影/细线规则）
  6. `Components & States`（核心组件命名与默认/悬停/按压/焦点/禁用态）
  7. `Layout & Rhythm`（页面疏密与压缩—释放节奏）
  8. `Project-Scoped Do's & Don'ts`（**仅针对本项目**的 3–5 条取舍规则，不写放之四海而皆准的教条）

## 3. 独立可视化标本页（Standalone Visual Specimen `preview.html`）

交付重要原型或前端重构方案时，与正式产品页**并列交付**一张独立的 **Design System Specimen（视觉规范标本页）**，供人类一眼核验、点击复制色号并与本地编码 AI 对齐：
- **实时双主题切换**：展示暗房/日间两套 Token 实际渲染效果。
- **可点击复制的色板与角色卡**：点击任意色卡直接复制 Hex/Token 名。
- **真实字阶标本**：直观呈现 8:1–10:1 展示字到等宽元数据字的实际比例。
- **可交互组件与状态矩阵**：真实可点击/悬停的 Primary / Secondary / Ghost / Disabled 按钮、标签与输入框。
- **5 大风格旋钮宣言与本项目 Do's / Don'ts**：明确交代这套视觉语言“为什么长这样”。
- **正式产品页保持 100% 纯粹**：不往正式产品的顶栏或页脚硬塞“设计规范抽屉”按钮，保持品牌体验零出戏。


## 4. 受约束品牌色映射（OKLCH Clamping）与 APCA 对比度校验

绝不把用户或 Logo 里的原始刺眼 Hex 直接铺到页面上，而是通过色彩科学自动映射，让小白哪怕只给一个品牌主色也能直接产出高级协调的色板：

1. **保色相、收明度与彩度（OKLCH Corridor Clamping）**：保留品牌主色的色相 `H`，将明度 `L` 和彩度 `C` 收束进当前视觉基底允许的安全走廊：
   - **浅色纸张 / 瑞士网格 / 侘寂基底**：主强调色收束在 `L ∈ [0.42, 0.58]`、`C ≤ 0.16`；浅色底衬用 `L ≥ 0.94`、`C ≤ 0.03`。
   - **深色黑曜石 / 太空遥测 / 暗房基底**：主强调色收束在 `L ∈ [0.65, 0.78]`、`C ≤ 0.19`；避免过暗发脏或过亮刺眼。
   - **工业触感 / 粗野 / 包豪斯基底**：允许高纯度信号点缀 `L ∈ [0.54, 0.66]`、`C ≤ 0.22`，但严格限制面积 `≤ 10%`。
2. **自动派生 5 个语义 Token**：`--brand-accent`（主信号色）、`--brand-soft`（12–16% 透明浅底）、`--brand-border`（24–32% 描边）、`--brand-ink`（高对比可读文字色）、`--brand-on-accent`（主色按钮上的纯白或深炭文字）。
3. **WCAG + APCA 双重对比度底线**：
   - 正文与核心标签：**WCAG ≥ 4.5:1** 且 **APCA `Lc ≥ 75`**
   - 标题、按钮文字与关键数据：**WCAG ≥ 3:1** 且 **APCA `Lc ≥ 60`**
   - 细边框与次级装饰刻度：**APCA `Lc ≥ 30–45`**（确保看得清层次，但不抢主内容视线）

## 5. Gate 2 交付前真实渲染体检（Playwright Layout Validator）

在把 HTML Demo 交给人类评审前，优先执行真实渲染测量脚本（而非只靠静态代码目测）：
```bash
python3 scripts/layout_validator.py <demo.html> --mobile
```
脚本在 `1440×900`（桌面）与 `390×844`（移动）真实渲染后自动核查 8 项几何指标（`R1` 横向溢出、`R2` 卡片文字裁切、`R3` 交互按钮重叠碰撞、`R4` 最小可读字号、`R6` 首屏四横带留白均衡、`R7` 破图或零尺寸 SVG/Canvas、`R8` 控制台 JS 报错），发现 `ERROR` 自动修复后再交付。
