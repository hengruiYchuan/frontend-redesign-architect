# Live Browser Capture & Post-Refactor Visual Regression (实景浏览器全站采图与改后验收)

当运行环境具备真实浏览器工具（如 `ego-browser`、Playwright MCP、Chrome DevTools MCP、Puppeteer 等）且用户提供了可访问的预览地址（如 `http://127.0.0.1:3199`）时，启用本流程；若无浏览器工具或用户仅上传了静态截图，则**自动降级**为常规截图输入模式，不影响主流程。

> **核心定位**：本流程的目标是**全面、无死角地截取所有角色、所有路由与所有关键 UI 状态的实景画面**（为 Step 1 缺陷标注与架构重构提供完整输入），而不是替项目写业务 QA 测试用例。

## 1. 工具无关与视口锁定原则 (Tool-Agnostic & Viewport Lock)

- **不绑定单一工具**：优先使用当前环境已挂载的浏览器工具（`ego-browser` / Playwright / Chrome DevTools MCP）。
- **强制锁定视口与缩放**：截图前必须显式设置桌面视口 `1440×900` 且 `deviceScaleFactor: 1`（或等效 100% 缩放），避免 Windows 110%/125% 系统 DPI 导致截图右侧/底部被裁切。
- **等待渲染就绪**：每页截图前等待网络空闲与 Web 字体加载完成（`await document.fonts.ready`）。

## 2. 改造前：代码摸底 → 权限确认 → 多角色全状态采图 (Step -1)

真实全栈项目往往包含前后端、登录鉴权、多身份视角（如普通用户端 / 管理员后台 / 第三方工作人员工作台）以及受额度、积分或业务状态门控的页面。**严禁盲目只开一个首页就草草截图**，必须按以下三步执行：

### Step -1A：只读遍历代码，先摸清全站版图（不改业务代码）
若用户授权读取本地项目目录，开浏览器前先做一次快速**只读代码扫描**（路由表、`app/` 或 `pages/` 目录、鉴权与 RBAC 角色定义、工作台入口、额度/套餐门控逻辑、已有 seed 脚本），输出一份《全站采图清单》：
1. **角色与工作台清单**：列出所有独立身份/入口（例如：访客/登录态、普通用户、管理员、第三方工作人员工作台等）。
2. **全路由清单**：每个角色下的一级页面、二级详情/编辑页、独立流程页。
3. **关键 UI 状态矩阵**：每页需要覆盖的画面状态（空状态、有数据常规态、高数据量/分页态、关键弹窗/抽屉/表单态、额度受限/权限受限态、深浅主题态）。
4. **采图前置依赖**：哪些页面需要特定角色账号、哪些页面需要测试数据或额度/余额才能正常展开截图。

### Step -1B：环境安全与前置权限确认门禁（必须先问再动）
在创建任何账号、写入测试数据或调整额度前，**必须先向用户一次性确认以下 3 件事**（严禁在未确认环境时擅自写库）：
1. **环境确认**：确认当前预览地址与数据库是否为**本地/测试环境**（非生产环境）。
2. **多角色账号权限**：申请权限按角色初始化测试账号（例如普通用户、管理员、第三方工作人员各 1 个，建议使用隔离前缀如 `redesign_capture_*`），或请用户直接提供现成的测试账号。
3. **测试额度与演示数据权限**：若部分页面/功能依赖额度、点数、余额或前置业务记录才能渲染完整画面，明确询问用户**“当前测试环境是否允许加额度 / 注入演示数据用于全页面截图”**；获得授权后再执行初始化，并在采图结束后按用户意愿决定保留或清理。

### Step -1C：按角色切换，全量截取实景图 + 跑渲染探针
拿到权限并完成测试账号/额度初始化后，用浏览器依次登录每个角色：
1. **逐角色逐路由采图**：按 `1440×900`（`dpr=1`）遍历《全站采图清单》中的所有路由与关键状态（包括弹窗、抽屉、空态、满数据态、额度触发态），按角色与状态清晰命名，如：
   - `user_01-dashboard-normal.png`、`user_02-library-empty.png`
   - `staff_01-workbench-queue.png`、`staff_02-order-modal.png`
   - `admin_01-quota-settings.png`
2. **每页运行轻量 JS 渲染探针（必跑）**：光看像素容易漏掉隐形硬伤，每页截图后执行以下探针脚本，将 JSON 结果一并喂给 Step 1 缺陷诊断：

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

1. **多角色实景复截**：在本地开发服务运行后，用浏览器工具（如 `ego-browser` / Playwright）以 `1440×900`（`dpr=1`）覆盖所有改造后的角色、核心路由与关键状态重新截图。
2. **探针复测**：对每个页面重跑上述 JS 渲染探针，确认：
   - 声明的 Web 字体已真实 `loaded`（禁止静默回退系统默认宋体）。
   - `overflowX === false`、`duplicateButtons` 中无侧栏/主操作重复按钮。
3. **逐路径真点击验证**：
   - 侧栏收起/展开平滑无硬跳，且展开/收起按钮全局互斥唯一。
   - 列表中所有呈现为可点击提示的文字/箭头（如 `精读 →`）必须真实可点跳转，禁止被外层 `stopPropagation()` 吞掉点击事件。
   - 筛选 → 进全页精读 → 写批注 → 点返回，原 URL 参数与筛选结果无损恢复。
4. **对照原型自查**：把新截图与定稿 HTML 原型逐页对照，重点排查「顶栏与正文大标题重复」「双竖线边框」「一屏双搜索框」「原生 `<select>` 出戏」等体感降级点，修完后再向用户汇报交付。
