# Brand Logo, Purposeful Motion & Lightweight 3D Visuals (品牌 Logo、商业动效与轻量 3D 视效)

本模块负责将商业前端从“好看的静态排版”拉升到“有生命力、有品牌辨识度的旗舰级体验”，同时严守性能、可访问性与反廉价炫技底线。

---

## 一、品牌 Logo 矢量工艺与动态化（Brand Logo & Animated Logo）

商业项目绝不用「纯文字 + 通用图标库里的随机图标」冒充品牌 Logo。当项目缺少高质量矢量 Logo 或需要品牌升级时，按以下流程产出：

### 1. 矢量构型与双项硬测试
- **几何克制**：用不超过 3–5 个基础几何原语（圆、圆角矩形、布尔切割、贝塞尔曲线）构成高识别度图形标（Logomark），避免复杂碎线条。
- **单色剪影测试（Monochrome Silhouette Test）**：把 Logo 全部填充成纯黑 `#000` 和纯白 `#FFF`，检查轮廓是否依然清晰可辨（不依赖渐变色才能看清）。
- **16px 极小尺寸测试（Favicon Legibility Test）**：缩到 `16×16` 检查细节是否糊成一团；若糊掉，立刻简化负空间与线条粗细。
- **标准交付套件**：
  - `Logomark`（独立图形标，用于折叠侧栏与 Favicon）
  - `Lockup`（图形标 + 定制字距 Wordmark，用于顶栏与登录页）
  - 浅底版 + 深底反白版（使用 `currentColor` 与主题变量）

### 2. Logo 丝滑 SVG 动效（Animated Brand Reveal）
适用于登录页、首屏加载、品牌切换或悬浮微反馈：
- **路径描边入场（Stroke Draw-On）**：通过 `stroke-dasharray` + `stroke-dashoffset` 配合 `cubic-bezier(0.22, 1, 0.36, 1)` 在 `550ms–800ms` 内画出轮廓，随后填充品牌色（`opacity: 0 -> 1`）。
- **组件错峰组装（Staggered Geometry）**：多部件 Logo 按 `60ms` 间隔依次 `translateY(6px) scale(0.96) -> none` 归位，干净利落不拖沓。
- **AI 处理中品牌态**：Logo 呼吸脉动或核心几何部件缓慢旋转/流光，替代廉价的默认圆圈 Spinner。

---

## 二、商业级有目的动效（Purposeful Commercial Motion）

动效必须服务于**空间关系、状态反馈或成品预览**，绝不为了动而动：

| 场景 | 商业级实现方案 | 严禁出现的廉价做法 |
| :--- | :--- | :--- |
| **成品/模板 Bento 卡片** | 悬停时微抬 `translateY(-2px)` + 内部封面慢速缩放 `scale(1.03)`；支持视频/动图时静音自动播放 2–3s 预览 | 卡片剧烈弹跳、整卡乱晃、全站 `transition: all` |
| **AI 生成 / 音频处理态** | 定制骨架屏流光（Shimmer）+ 实时律动声波条（SVG/CSS `scaleY`）+ 分阶段状态文案 | 干巴巴的蓝色默认转圈圈 + 无进度提示 |
| **指针聚光与边框高光** | 监听 `pointermove` 仅更新 CSS 变量 `--mx`/`--my`，在卡片表层或 1px 边框投射克制微光（Spotlight Border） | 满屏大面积霓虹光斑污染正文可读性 |
| **数字与指标变化** | 关键 KPI/积分采用 `tabular-nums` 短时滚数（`400ms–600ms` ease-out） | 每次 hover 或滚动都反复重播数字动画 |
| **面板/弹窗/命令面板** | `scale(0.96) -> 1` + `opacity`（`180ms–200ms`），离开比进入略快（`140ms`） | 超过 `500ms` 的拖沓入场、从屏幕外飞入 |

**硬性性能与无障碍纪律**：
- 动画属性**只允许驱动 GPU 合成属性**（`transform`、`opacity`、`clip-path`、`stroke-dashoffset`），严禁动画 `width`/`height`/`top`/`left`/`margin`。
- **必须提供 `@media (prefers-reduced-motion: reduce)` 降级**：关闭位移动画、循环粒子、自动播放视频与 3D 旋转，保留即时的状态切换与完整静态视觉。

---

## 三、轻量 3D 视效与商业表面材质（Lightweight 3D & Surface Craft）

> **反“为了 3D 而 3D”硬红线**：3D 永远不是高级感的默认答案。**严禁端出粗糙的通用 3D 几何体**（如悬浮塑料方块、默认球体、廉价线框环）凑数。若项目更适合高精度 2D 物理拟物材质（分层磨砂玻璃、缝线皮革、折痕纸张）、精密状态机微交互或光学排版，优先用 2D 做到 10 分，不强上 3D。

仅在叙事确实需要空间纵深的 **对外商业落地页 Hero、创作者端旗舰展示卡、硬件/器物展示区** 按需启用（严禁放进高密度 Admin 表格页与正文精读区）：

### 1. 零依赖 CSS 3D 景深交互（首选，轻快稳）
- **微景深悬浮卡片 / 物件架**：父级 `perspective: 1000px`，子级根据指针偏移施加克制的 `rotateX` / `rotateY`（**最大角度限制在 ±6° 以内**），内部图标或产品 UI 浮层通过 `translateZ(18px)` 拉出真实物理景深，配一层随指针移动的极淡镜面高光层（`opacity: 0.08–0.14`）。
- **物理分层投影**：底阴影（环境散射）+ 贴地阴影（接触暗部）+ 深色模式顶光棱线（`inset 0 1px 0 rgba(255,255,255,0.08)`），让卡片具备真实硬件/精装出版物质感。

### 2. WebGL / Three.js / Canvas 3D 视觉预算（高阶商业 Hero 按需启用）
当项目叙事或用户勾选的招牌亮点确实需要旗舰级 3D 场景、流体折射或高阶 Shader 视效时：
- **单上下文铁律**：整页最多 **1 个 WebGL Context**，绝不在多个卡片里各自 `new THREE.WebGLRenderer()` 导致浏览器上下文崩溃。
- **可读性绝对优先**：3D/Shader 背景只做氛围衬托，文字叠加区域必须有清晰对比度保护层；严禁让高速闪烁粒子直接穿过正文。
- **帧率与销毁门禁**：锁定 `devicePixelRatio <= 2`，离开视口时通过 `IntersectionObserver` 暂停 `requestAnimationFrame` 循环，组件卸载时必须 `dispose()` 几何体与材质；若 WebGL 不可用或开启减少动态效果，自动回退为静态高清 Poster 图或 CSS 渐变材质。

### 3. 表面材质层（告别塑料平面感）
- **极微胶片/纸张噪点**：通过内联 SVG `feTurbulence` 生成低透明度噪点层（浅色 `opacity: 0.025`，深色 `opacity: 0.035`，`pointer-events: none`），瞬间消除大面积纯色的“塑料感”。
- **工程点阵/细网格底纹**：用于画布区、预览区或 Hero 背景的极淡点阵（`radial-gradient` 1px 点，`rgba(..., 0.08)`），外围用 `mask-image: radial-gradient(...)` 自然羽化淡出，绝不生硬截断。
