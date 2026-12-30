# Visual Review Canvas & Copy-on-Write Iteration Protocol

本协议为 `frontend-redesign-architect` 定义标准化的**本地视觉评审画板（Visual Review Canvas）**与**按页锁定增量迭代（Copy-on-Write Versioning）**机制，取代在聊天框或零散文件夹里贴裸截图的低效评审方式。

## 1. 隔离目录、版本编号与 `.gitignore` 规则

所有评审画板数据必须写入项目根目录下的 `.redesign-board/`，且**首次初始化时必须将 `.redesign-board/` 追加至 `.gitignore`**，确保评审过程零污染正式代码仓库的 `git status`。

- **Mode A（诊断式重构）**：`v1` 为改造前旧版现状 + AI 诊断红标，`v2` 为首次改版，`v3..vN` 为按页锁定增量迭代。
- **Mode B（零参考全量重做）**：设计期间严禁看旧图，先独立完成全新重做 `v1`；**`v1` 完成后解除视觉隔离，只要本地/线上存在旧前端，交付画板前必须强制补拍旧版写入 `v0`（`type: "diagnosis"`, `label: "v0 旧版现状（改造前）"`）**，让用户在画板中直接用 `v0 vs v1` 拉卷帘感受改造前后的强烈反差。仅当全新建站压根无旧版时才允许单版本 `v1`（画板将自动置灰对比按钮，杜绝 `v1 vs v1` 误导）。

```text
.redesign-board/
├── board-config.json              # 项目名、页面节点坐标与拓扑连线
└── versions/
    ├── v0/                        # （Mode B 专用）新版 v1 完成后补拍的旧版对照组，排序自动位于 v1 之前
    │   ├── manifest.json          # type: "diagnosis"，供 v0 vs v1 卷帘/分屏直观对比
    │   └── screens/
    │       └── ...
    ├── v1/                        # Mode A 为旧版诊断 / Mode B 为全新重做首版；历史版本只追加永不覆盖
    │   ├── manifest.json
    │   └── screens/
    │       ├── login.png
    │       ├── home.png
    │       └── workshop.png
    ├── v2/
    │   ├── manifest.json          # AI 设计理念蓝标 + Mode Dials + Changelog
    │   ├── screens/
    │   │   ├── login.png
    │   │   ├── home.png
    │   │   └── workshop.png
    │   └── user-feedback.json     # 用户在画板上点击「保存批注」时由 review_board.py 自动落盘
    └── v3/
        ├── manifest.json          # Copy-on-Write：仅批注页指向 v3，其余页锁定继承自 v2
        └── screens/
            └── login.png          # v3 目录仅存放本轮真正重新生成的页面
```


## 1.5 全页面零遗漏铺屏铁律（Zero-Omission Screen Coverage）与一站式画布集成

- **严禁偷懒把全站压缩成 5–6 张“汇总代表卡”**：凡项目存在多个角色与二级子视图（例如登录、工作台首页、各独立创作工坊/编辑器、审片/作品详情、任务队列、素材库、充值/套餐、代理经营/进货/客户、管理审批/调账等），**必须将所有一级页与核心二级业务页全部拆成独立画板节点写入 `board-config.json` 与 `manifest.json`**，按角色/模块分泳道（分行）整齐排布在画布上，绝不允许把大量二级页面藏进单个截图里敷衍了事。
- **一站式画布收口（1 个入口看全部）**：将 `DESIGN.md`、`design-specimen.html`（设计理念、5 大风格旋钮、数字资产、色板字阶）与 `preview-demo.html`（可交互原型）直接放在 `.redesign-board/` 根目录下，`review_board.py` 会自动探测并挂载进画板顶栏的 **`设计规范 & 资产`** 与 **`交互原型`** 标签页——向用户交付时只需给 **1 个评审画板地址**，无需让用户在 4 个零散链接间来回跳转。

## 2. 标准 JSON 数据契约

### 2.1 `board-config.json`

```json
{
  "projectName": "叙白 XUBAI",
  "subtitle": "视觉评审与增量迭代画板",
  "screens": [
    { "id": "login", "name": "登录页", "route": "/login", "x": 80, "y": 140, "w": 540, "h": 338 },
    { "id": "home", "name": "创作者首页", "route": "/studio", "x": 740, "y": 140, "w": 540, "h": 338 },
    { "id": "workshop", "name": "创作工坊", "route": "/workshop", "x": 1400, "y": 140, "w": 540, "h": 338 }
  ],
  "edges": [
    { "from": "login", "to": "home", "label": "登录成功" },
    { "from": "home", "to": "workshop", "label": "进入工坊" }
  ]
}
```

### 2.2 `versions/vN/manifest.json`

```json
{
  "id": "v2",
  "label": "v2 首次改版",
  "type": "redesign",
  "parent": "v1",
  "createdAt": "2026-12-29 14:30",
  "summary": "暖宣纸 + 黑胶暗房 + 陶土赤唯一情绪焦点",
  "globalCssHash": "sha256:e93b7d",
  "dials": [
    "color_posture = Committed",
    "shape_language = Role-Scoped Hybrid",
    "layout_grammar = 100svh 电影首屏 + 7:5 编辑节奏"
  ],
  "screens": {
    "login": {
      "src": "versions/v2/screens/login.png",
      "mobileSrc": "versions/v2/screens/login-mobile.png",
      "kind": "image",
      "origin_version": "v2",
      "locked": false,
      "inherited_from": null,
      "shared_style_drifted": false,
      "changelog": ["重构为 100svh 全出血电影画幅", "主 CTA 升级为陶土赤胶囊"],
      "aiNotes": [
        { "id": "r1", "x": 27, "y": 34, "tag": "构图", "title": "8:1 雕塑大字阶", "desc": "建立首屏情绪锚点。" }
      ]
    }
  }
}
```

- `type` 取值：`"diagnosis"`（旧版现状/诊断，画板渲染红色缺陷标）或 `"redesign"`（新版改版，画板渲染青蓝色设计意图标）。
- `mobileSrc`（强烈推荐）：对应页面的 H5 移动端实景截图（`390×844`），画板顶栏支持一键切换 **`🖥 桌面` / `📱 H5 移动`**，以真机比例进行拓扑、分屏与卷帘对比；若暂缺则画板自动显示友好占位提示，不影响桌面评审。
- `kind` 取值：`"image"`（PNG/JPG/WebP 截图，推荐）或 `"html"`（同源静态 HTML 演示页，画板以缩放 iframe 展示）。
- 画板内置**全视图缩放（拓扑 / 分屏 / 卷帘均支持 `50%–250%` 滚轮与按钮缩放）**及**一键全屏沉浸模式（`F` 键切换，`Esc` 退出）**。
- 坐标 `x`、`y`（及框选 `w`、`h`）统一采用 **0–100 百分比**，确保不同缩放倍率下精准对齐。

### 2.3 `versions/vN/user-feedback.json`（画板自动写回）

```json
{
  "version": "v2",
  "updatedAt": "2026-12-29T15:02:11Z",
  "items": [
    {
      "id": "fb_1735484531",
      "screenId": "login",
      "type": "box",
      "x": 56.0,
      "y": 20.0,
      "w": 39.0,
      "h": 66.0,
      "priority": "must",
      "text": "提亮登录卡边框对比度，并在主按钮下方增加微信一键快捷登录入口。"
    }
  ]
}
```

## 3. Copy-on-Write 按页锁定增量迭代铁律（v2 → v3 → v4 → v5）

当用户在画板上完成批注并点击 **「保存批注到工作区」** 后，本地 AI 收到迭代指令（例如「读取 v2 批注生成 v3」）时，必须严格执行以下 4 条规则：

1. **永不覆盖历史版本**：新建 `versions/v(N+1)/` 目录，禁止修改 `versions/v0..vN/` 下的任何 `manifest.json`、截图或 `user-feedback.json`。
2. **只重绘已批注页面**：读取 `versions/vN/user-feedback.json` 中的 `items`，提取去重后的 `annotatedScreenIds`：
   - **在 `annotatedScreenIds` 中的页面**：按批注坐标与修改意见定向更新原型/截图，输出到 `versions/v(N+1)/screens/<id>.png`，在清单中设置 `"origin_version": "v(N+1)"`、`"locked": false`、`"inherited_from": null`，并在 `changelog` 中逐条说明如何响应了对应批注。
   - **不在 `annotatedScreenIds` 中的页面**：**严禁重新生成或改动**！在 `versions/v(N+1)/manifest.json` 中直接复用上一版的 `src` 与 `origin_version`，并显式写入 `"locked": true` 与 `"inherited_from": "vN"`。
3. **共享样式漂移预警**：若定向修改某页时不得不修改了全局 `DESIGN.md` 或公共 CSS token（导致 `globalCssHash` 变化），对所有 `locked: true` 的继承页面标记 `"shared_style_drifted": true`，画板将自动显示温和提醒徽章，由用户决定是否顺手重拍验证，绝不私自覆盖锁定页。
4. **启动或刷新画板**：执行完新版本写入后，提醒用户刷新本地画板（或启动 `review_board.py`）查看新版本与锁标状态，**依然停在 Gate 2，未获用户明示定稿前严禁修改 `src/` 正式业务源码**。

## 4. 启动本地画板与静态导出命令

```bash
# 1. 初始化目录并自动加入 .gitignore
python3 scripts/review_board.py --dir .redesign-board --init

# 2. 启动零依赖本地评审画板（仅绑定 127.0.0.1，支持批注直接落盘）
python3 scripts/review_board.py --dir .redesign-board --port 4872

# 3. 导出可离线分享的单文件静态 HTML 快照（Tier 1 兜底）
python3 scripts/review_board.py --dir .redesign-board --export-static review-snapshot.html

# 4. 一键清理/重做（也可直接在画板右上角点「🗑 清理/重做」按钮，绝不触碰 src/ 代码）
python3 scripts/review_board.py --dir .redesign-board --reset --keep-v0   # 清空新版与旧原型，保留 v0 旧版对照
python3 scripts/review_board.py --dir .redesign-board --reset             # 一键清空全部版本与原型
python3 scripts/review_board.py --dir .redesign-board --purge             # 连 .redesign-board/ 目录一起删干净
```

## 5. 交互原型实时双层批注协议（Desktop / H5 同源批注）

评审画板的「交互原型」视图支持**按版本独立挂载并切换交互原型**（如 `v0` 现状可交互审查、`v1`/`v2` 新原型对比）：
- **按版本原型解析顺序**：① `manifest.json` 配置 `"prototypeProxy": "http://127.0.0.1:<port>"`（仅允许本机回环地址）时，`review_board.py` 自动以同源 `/live/<versionId>/` 反向代理该版本的真实前端应用（自动剥离 `X-Frame-Options` / `CSP` 并转发 `/api`、`/src`、`/@vite/client` 等同源请求，使 `v0` 真实 React/Vite 应用也能被同源 `elementFromPoint` 抓取与双态批注）；② `manifest.json` 显式声明的 `prototypeUrl`；③ 版本目录内的 `versions/<versionId>/preview-demo.html`；④ 非 `diagnosis` 版本兼容回退到根目录 `preview-demo.html`（严禁误将其挂给 `diagnosis` 旧版基线）。
- **无原型版本提示**：切到未挂载原型的版本时不显示 `about:blank` 白屏，而是展示深色空态卡片（支持一键返回画板拓扑或切到有原型的版本），右侧栏也不会串页展示无关 AI 诊断。
- **双态批注模式与 Z 轴高精度拾取引擎（v8.4）**（桌面 `1440×900` 与 H5 `390×844`）：
  - **交互浏览 (`V`)**：默认模式，批注覆盖层 `pointer-events: none`，点击完全透传给原型；已有批注标签仍悬浮可见，点击标签可定位右侧批注详情。
  - **图钉批注 (`P`) / 框选批注 (`B`)**：启用全尺寸批注覆盖层并按 `Esc` 随时退回浏览态（进出批注模式不误关原型内部已打开的弹窗/抽屉）。
  - **精准 DOM / 背景 / 整组拾取**：使用 `elementsFromPoint(x, y)` 遍历完整 Z 轴堆叠，自动区分 `hitKind`：`text`（精确文字）、`control`（交互控件）、`media-bg`（穿透透明布局容器与 `pointer-events: none` 蒙层定位底层 `<img>/<video>/<canvas>` 或有效背景图，过滤噪点纹理）、`container`（布局容器）、`group`（框选聚合多个子元素）。严禁对大型布局容器递归读取 `el.innerText`，仅对叶子/文本元素或直接文本节点 `nodeType === 3` 提取 `directText`；框选跨多个控件时计算最近公共祖先容器与 `boxItems[]`。
  - **悬停高亮与弹窗图层切换芯片**：在 `P` / `B` 模式下实时高亮预选目标（`#demoHoverBox` / `#demoHoverTag`）；弹窗内提供 `#modalLayerChips` 候选图层芯片（如「背景图层 vs 布局容器」「整组控件 vs 单个按钮」），确认前可自由切换目标。
  - **结构化落盘字段（兼容 `user-feedback.json`）**：自动记录 `viewMode: "prototype"`、`viewport: "desktop" | "h5"`、`viewportPx`、`themeState`、百分比 `x/y`（框选含 `w/h`）、滚动偏移 `scrollX/scrollY`、当前路由 `screenId/route` 以及 `targetElement`（含 `hitKind`、`hitKindLabel`、`selector`、`domPath`、`directText`、`bgImageSrc`、`boxItems`、`summary`）。按「当前版本 + 当前子页 + 当前视口」过滤展示，切版、切页或切端不串位。
- **免登角色/页面直通协议（`reviewAuth`，零改动业务 `src/`）**：
  - 在 `versions/<ver>/manifest.json` 中配置 `reviewAuth`（`storageKey`、`mockApiFile`、`apiPrefix`、`defaultMode` 及 `roles[]` 含 `id`/`label`/`defaultRoute`/`screenIds`/`screenPrefixes`/`session`）。
  - `review_board.py` 提供 `POST /api/review-session` 下发 `__rb_review_role` 与 `__rb_review_mode` Cookie；当处于免登角色且模式为 `mock` 时，对 `apiPrefix`（默认 `/api/v1`）请求按本地 `review-mock-api.json` 最长前缀路由直接回写 JSON/二进制响应，避免因真实后端 401 触发前端 `clearSession()` 退回登录页，同时所有页面资源与 Vite/React 实时渲染仍 100% 走同源代理。
  - 画板「交互原型」视图顶部提供 `#demoSubBar` 外置导航条：一键切换「访客登录 / 创作者 / 代理 / 运营管理」角色，以及在 `免登演示数据` 与 `直连后端` 间切换，并通过下拉菜单与上下页按钮直达全部页面。
- **双模式本地 AI 迭代指令与防误删护栏（v8.4 / v8.5）**：
  - 右侧栏底部提供 `直接改源码 (src/)` 与 `仅改原型 (锁 src/)` 双模式切换：对挂载真实开发服务的 `diagnosis` 基线（如 `v0`）默认输出允许定向改 `src/` + 回拍 `v(N+1)` 对比的指令；对独立原型版本默认保持 Gate 2 Copy-on-Write 锁 `src/` 协议。
  - 复制指令包含完整 `hitKind`、`domPath`、`directText`、`bgImageSrc`、`boxItems`、`viewportPx`、`themeState`、`issueTags` 及安全护栏（严禁对容器级命中盲删整个父容器；整组命中按整组容器改造；背景图层命中须替换底层媒体资源而非前景文案）。
  - **v8.5 常用缺陷快捷点选与防错增强**：
    - 批注弹窗内置 `#modalQuickTags` 12 项高频 AI 缺陷快捷标签（如「布局不合理」「没有对齐」「元素间距有问题」「内边距有问题」「H5 适配有问题」「冗余辅助文字太多」等），支持多选并支持**零打字直接确认落盘**（写入 `issueTags[]`，若未写字则自动拼为 `text`）。
    - 支持 `board-config.json` 的 `routeLabels` 二级子路由中文映射；未登记画板节点（如 `#/partner/orders`、`#/admin/settings`）自动显示真实路由名称，**严禁回退显示为「登录」**；右侧批注卡片点击跳转也按真实路由直达。
    - 点击「复制给本地 AI」时自动静默同步落盘 `user-feedback.json`，避免忘点保存导致指令与磁盘批注不一致。
    - **v8.6 双端视口完整记录与画布交互增强**：
      - **H5 / 桌面批注全链路区分**：交互原型与画板拓扑截图落盘均记录 `viewport: "desktop" | "h5"`；拓扑与分屏在 H5（`390×844`）模式按 `viewport` 独立渲染对应批注（卷帘对比仅展示整页图像），不再整体隐藏；顶栏 `🖥 桌面` / `📱 H5` 按钮实时显示当前版本各视口批注数，复制给本地 AI 的指令对原型与截图来源均显式带 `视口=…`。
      - **批注管理增强**：右侧批注面板内置「全部 / 本页 / 🖥 桌面 / 📱 H5」筛选条与必改/建议统计；支持弹窗原地编辑（保留原 ID、坐标与目标图层）与删除撤销（Toast 撤销按钮 + `Ctrl/Cmd+Z`）；悬停批注卡片与画布/原型图钉双向联动高亮；点击批注卡片自动切换对应版本/视口/页面并恢复原型滚动偏移（截图批注则居中聚焦对应画板）；未知路由在 `#demoScreenSel` 追加显示「当前页：…」；新增 `D` 切桌面/H5、`H` 显隐我的批注、`?` 打开快捷键速查弹窗。
