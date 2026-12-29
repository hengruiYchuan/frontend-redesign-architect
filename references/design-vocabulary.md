# Reverse-Lookup Design Vocabulary & Single-Move Steering Verbs

Use this reference to translate vague human aesthetic requests (Chinese or English) into exact CSS/layout decisions, and to steer iterations with surgical single-move verbs instead of vague "make it prettier" rewrites.

---

## 1. 15 Expressive Archetype Quick-Trigger Dictionary

When a user describes a mood, brand vibe, or visual metaphor, map directly to the matching archetype in `references/dashboard-craft.md`:

| User Phrase (中文 / English) | Target Archetype | Core Visual Signature |
| :--- | :--- | :--- |
| 毛玻璃、磨砂透明、弥散光、果味、Grove 风、ambient glass | `A01` Ambient Glass Bento | OKLCH 弥散底 + 46% 乳白 + 1px 62% 细白边 + 30px 圆角 |
| 工业风、硬件感、Teenage Engineering、Nothing、机械按键、点阵屏 | `A02` Tactile Industrial | 哑光冷灰塑料 + 凹陷 OLED 槽 + 安全橙 `#FF4D00` + 精密微标 |
| 纸质感、手账、温润阅读、Notion/Obsidian 高级版、warm paper | `A03` Warm Paper & Ink | 燕麦纸纹底 `#F4EFE6` + 油墨黑衬线 + 虚线/印章点缀 |
| 陶泥、软萌、圆润、奶油风、健康生活感、clay / ceramic | `A04` Ceramic & Soft Clay | 温润陶白 + 柔和高光浮雕 + 鼠尾草绿/陶桃色胶囊 |
| 拉丝金属、博朗、Dieter Rams、汽车仪表、精密刻度 | `A05` Brushed Aluminum | 阳极氧化银灰 + 深色表盘 + 博朗红/绿微灯 + 刻度尺 |
| 瑞士网格、杂志感、画册、编辑风、不要圆角阴影、editorial | `A06` Editorial Swiss Grid | 零圆角零阴影 + 1px 锐利黑线网格 + 超大衬线数字 + 单点朱红 |
| 新粗野、硬描边、撞色、独立开发者、neo-brutalism | `A07` Neo-Brutalism | 2.5px 纯黑硬框 + `4px 4px 0` 零模糊投影 + 高饱和色块 |
| 包豪斯、蒙德里安、几何色块、现代艺术展、bauhaus | `A08` Bauhaus Color-Block | 红黄蓝黑原色块直接构图 + 纯几何圆形/半圆数据原语 |
| 日式极简、无印良品、侘寂、大留白、禅意、zen minimal | `A09` Japanese Zen Minimal | 亚麻白底 + >42% 留白 + 极细墨线 + 极克制靛蓝/苔绿 |
| 金融时报、FT 报刊、彭博印刷、投研研报、broadsheet | `A10` Broadsheet Financial | 鲑鱼粉纸底 `#FFF1E5` + 双线报头 + 衬线大字 + 深青/酒红 |
| 黑曜石、Linear 风、Raycast、高级暗黑、顶部高光边 | `A11` Obsidian Specular Rim | `#09090B` 深炭黑 + 顶部 1px 渐变金属高光边 + 手术级微光 |
| 复古终端、黑客、CRT、示波器、荧光绿、phosphor HUD | `A12` Retro Phosphor HUD | 深黑绿底 + 微弱扫描线 + 纯等宽字体 + 荧光绿波形 |
| 太空控制中心、SpaceX、NASA、遥测大屏、aerospace HUD | `A13` Aerospace Telemetry | 深渊蓝黑 + 坐标微网格 + 轨道环/遥测刻度 + 青/琥珀 |
| 暗房、徕卡、达芬奇调色台、胶片感、cine darkroom | `A14` Darkroom Cine LUT | 暖炭黑 `#121110` + 暗房安全红 + 曝光标尺/直方图波形 |
| 数据艺术、等高线、地形图、不要边框、data art | `A15` Ambient Data Art | 无边框深海底 + 等高线/流体波纹直接作主角 + 悬浮数字 |

---

## 2. Structural & Craft Term Translations

| Everyday Feedback | Exact Design Term | Concrete Engineering Action |
| :--- | :--- | :--- |
| "看起来太挤、喘不过气" | **Optical Breathing Room** | Increase outer container padding (`24px–32px`), grid gap (`16px–20px`), cut secondary card metadata by 40%. |
| "卡片都长得一样很呆板" | **Asymmetric Bento Hierarchy** | Promote 1 hero metric to `2×2` span; demote secondary items to `2×1` and `1×1` tiles; vary visual primitives. |
| "数字跳来跳去/对不齐" | **Tabular Numerals** | Apply `font-variant-numeric: tabular-nums` + explicit baseline alignment across KPI rows. |
| "边缘发糊/显得脏" | **Hairline Rim Precision** | Replace heavy `box-shadow` blur with `1px` calibrated translucent or tinted stroke (`rgba` / `color-mix`). |
| "主次不分、不知道先看哪" | **Visual Weight Anchor** | Enforce a `3:1` scale jump between Hero KPI (`44px–64px`) and secondary labels (`11px–13px`). |
| "图表太丑像默认模板" | **Bespoke Data Primitive** | Swap generic pie/bar chart for domain-native primitive (LED dot-matrix, sonar pulse, pill timeline, exposure scale, contour). |
| "颜色太乱像圣诞树" | **60-30-10 Chromatic Discipline** | 60% neutral canvas, 30% quiet surface/ink hierarchy, <=10% single semantic accent reserved for active state or alert. |

---

## 3. Single-Move Steering Verbs (Surgical Iteration)

When the user gives a short directional cue, execute **only that axis** without breaking unrelated layout or tokens:

- **`distill`（提纯 / 做减法）**：Strip decorative borders, redundant badges, and filler labels; increase whitespace by 20–30%; keep only the 1 hero signal per card.
- **`bolder`（加张力 / 放大反差）**：Boost Hero numeral scale (`+25%`), sharpen border/shadow contrast, deepen primary accent saturation, tighten editorial tracking.
- **`quieter`（降噪 / 更克制）**：Drop background chroma by 30%, soften borders to hairline, move secondary text to muted ink, remove non-essential animations.
- **`polish`（精修 / 细节抛光）**：Align baselines, enforce `tabular-nums`, refine micro-hover transitions (`150–220ms cubic-bezier(0.22,1,0.36,1)`), verify `>= 4.5:1` WCAG contrast and responsive breakpoints.
