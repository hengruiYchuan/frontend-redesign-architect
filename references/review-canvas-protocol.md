# Visual Review Canvas & Copy-on-Write Iteration Protocol

本协议为 `frontend-redesign-architect` 定义标准化的**本地视觉评审画板（Visual Review Canvas）**与**按页锁定增量迭代（Copy-on-Write Versioning）**机制，取代在聊天框或零散文件夹里贴裸截图的低效评审方式。

## 1. 隔离目录与 `.gitignore` 规则

所有评审画板数据必须写入项目根目录下的 `.redesign-board/`，且**首次初始化时必须将 `.redesign-board/` 追加至 `.gitignore`**，确保评审过程零污染正式代码仓库的 `git status`。

```text
.redesign-board/
├── board-config.json              # 项目名、页面节点坐标与拓扑连线
└── versions/
    ├── v1/                        # 历史版本只追加、永不覆盖
    │   ├── manifest.json          # v1 现状截图 + AI 缺陷红标坐标
    │   └── screens/
    │       ├── login.png
    │       ├── home.png
    │       └── workshop.png
    ├── v2/
    │   ├── manifest.json          # v2 重构截图/原型 + AI 设计理念蓝标 + Mode Dials + Changelog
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

- `type` 取值：`"diagnosis"`（旧版诊断，画板渲染红色缺陷标）或 `"redesign"`（新版改版，画板渲染青蓝色设计意图标）。
- `kind` 取值：`"image"`（PNG/JPG/WebP 截图，推荐）或 `"html"`（同源静态 HTML 演示页，画板以缩放 iframe 展示）。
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

1. **永不覆盖历史版本**：新建 `versions/v(N+1)/` 目录，禁止修改 `versions/v1..vN/` 下的任何 `manifest.json`、截图或 `user-feedback.json`。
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
```

## 5. 交互原型视图与实时双态批注协议（v7 新增）

`assets/review-board.html` 内置 **「交互原型」** 视图（读取 `manifest.json` 的 `prototypeUrl` 字段，或自动匹配当前版本中的 `kind: "html"` 页面），支持桌面与 H5（390×844）双视口、全屏预览，以及**交互/批注双态实时叠加**：

1. **三态工具切换（`V` / `P` / `B`）**：默认「交互浏览 (`V`)」透传全部点击与滚动到原型 `<iframe>`；切入「图钉批注 (`P`)」或「框选批注 (`B`)」后，顶部激活透明批注层并冻结交互，可直接对已打开的弹窗、抽屉、下拉菜单或 H5 状态打点/框选，按 `Esc` 立即返回交互。
2. **同源 DOM 语义抓取**：落点时自动采集 `viewMode: "prototype"`、`viewport: "desktop" | "h5"`、`protoPage`（自动识别当前原型子页）、`scrollX/scrollY` 与 `targetElement`（通过同源 `elementFromPoint` 提取被点元素标签、ID 与前 32 字文本），一并写入 `user-feedback.json`，让本地 AI 精准定位组件修改。
