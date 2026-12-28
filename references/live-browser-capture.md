# Live Browser Capture & Post-Refactor Visual Regression (实景浏览器采图与改后验收)

当运行环境具备真实浏览器工具（如 `ego-browser`、Playwright MCP、Chrome DevTools MCP、Puppeteer 等）且用户提供了可访问的预览地址（如 `http://127.0.0.1:3199`）时，启用本流程；若无浏览器工具或用户仅上传了静态截图，则**自动降级**为常规截图输入模式，不影响主流程。

## 1. 工具无关与视口锁定原则 (Tool-Agnostic & Viewport Lock)

- **不绑定单一工具**：优先使用当前环境已挂载的浏览器工具（`ego-browser` / Playwright / Chrome DevTools MCP）。
- **强制锁定视口与缩放**：截图前必须显式设置桌面视口 `1440×900` 且 `deviceScaleFactor: 1`（或等效 100% 缩放），避免 Windows 110%/125% 系统 DPI 导致截图右侧/底部被裁切。
- **双态采图矩阵**：每个核心路由至少采集：
  1. **首屏常规态**（Default Above-the-Fold，等待网络空闲与字体加载完成 `await document.fonts.ready` 后再截）。
  2. **1 个关键交互态**（如侧栏收起态、搜索/筛选展开态、弹窗/抽屉打开态、深色模式或 1,000+ 条数据态）。

## 2. 改造前：全站实景采图 + 渲染探针 (Step -1: Live Capture & Telemetry)

在进入 Step 0 目的调研与 Step 1 原图标注前，按以下顺序采集真实页面：

1. **路由盘点**：打开入口 URL，读取主导航所有一级路由，再各点进 1 个典型详情/阅读/编辑二级路由，整理出完整页面清单。
2. **逐页截图**：按 `1440×900` 依次截取所有核心页面与关键交互态，命名规范如 `01-briefing-default.png`、`02-library-default.png`、`03-reader-default.png`。
3. **运行轻量渲染探针（必跑）**：光看像素容易漏掉隐形硬伤，每页截图后在页面上下文执行以下探针脚本，记录 JSON 结果喂给 Step 1 缺陷诊断：

```js
(() => {
  const h1 = document.querySelector("h1, h2");
  const bodyStyle = getComputedStyle(document.body);
  const h1Style = h1 ? getComputedStyle(h1) : null;
  const loadedFonts = [...document.fonts]
    .filter((f) => f.status === "loaded")
    .map((f) => `${f.family}:${f.weight}`);
  const overflowX =
    document.documentElement.scrollWidth >
    document.documentElement.clientWidth;
  const nativeSelects = document.querySelectorAll("select").length;
  const visibleButtons = [...document.querySelectorAll("button")].filter(
    (b) => b.offsetParent !== null,
  );
  const labelCounts = {};
  for (const b of visibleButtons) {
    const key = (
      b.getAttribute("aria-label") ||
      b.textContent ||
      ""
    ).trim();
    if (key) labelCounts[key] = (labelCounts[key] || 0) + 1;
  }
  const duplicateButtons = Object.entries(labelCounts).filter(
    ([, count]) => count > 1,
  );
  return {
    url: location.pathname + location.search,
    viewport: { w: innerWidth, h: innerHeight, dpr: devicePixelRatio },
    overflowX,
    bodyFont: bodyStyle.fontFamily,
    h1Font: h1Style ? h1Style.fontFamily : null,
    loadedFonts: [...new Set(loadedFonts)],
    nativeSelects,
    duplicateButtons,
  };
})();
```

### 探针红旗速判
- `loadedFonts` 为空或缺少声明的衬线/正文字体 → **字体未加载红旗**（Windows 下极易退回锯齿宋体 `SimSun`）。
- `overflowX === true` → **横向溢出红旗**（排查 `100vw` / `w-screen` / 宽表无滚动容器）。
- `duplicateButtons` 非空（尤其是折叠侧栏/搜索按钮出现 ≥2 次）→ **同功能双按钮红旗**。
- `nativeSelects > 0` → **系统原生丑下拉框提醒**（检查是否破坏整体视觉质感）。

## 3. 改造后：视觉回归与交互手感验收 (Post-Refactor Verification Gate)

在 Step 5 输出给本地编程 AI（Claude Code / Cursor / Codex 等）的改造指令末尾，**必须附上以下实景验收门禁**，禁止只凭 `build/lint/test` 通过就交稿：

1. **实景复截**：在本地开发服务运行后，用浏览器工具（如 `ego-browser` / Playwright）以 `1440×900`（`dpr=1`）对所有改造后的页面重新截图。
2. **探针复测**：对每个页面重跑上述 JS 渲染探针，确认：
   - 声明的 Web 字体已真实 `loaded`（禁止静默回退系统默认宋体）。
   - `overflowX === false`、`duplicateButtons` 中无侧栏/主操作重复按钮。
3. **逐路径真点击验证**：
   - 侧栏收起/展开平滑无硬跳，且展开/收起按钮全局互斥唯一。
   - 列表中所有呈现为可点击提示的文字/箭头（如 `精读 →`）必须真实可点跳转，禁止被外层 `stopPropagation()` 吞掉点击事件。
   - 筛选 → 进全页精读 → 写批注 → 点返回，原 URL 参数与筛选结果无损恢复。
4. **对照原型自查**：把新截图与定稿 HTML 原型逐页对照，重点排查「顶栏与正文大标题重复」「双竖线边框」「一屏双搜索框」「原生 `<select>` 出戏」等体感降级点，修完后再向用户汇报交付。
