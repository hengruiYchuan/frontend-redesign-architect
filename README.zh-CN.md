# frontend-redesign-architect

[English](./README.md) | 简体中文

面向 Claude Code、Codex、Cursor、Gemini 等编程 Agent 的**一站式前端 UI/UX 重构、7 层商业视觉资产与 9.5–10 分惊艳巧思**开源技能包——全程不直接修改你的本地业务源码。

> **核心理念**：代码工整 + 视觉资产齐备 = **8 分及格线**；要做出让人第一眼惊艳、用起来爱不释手的 **9.5–10 分商业作品**，必须再叠加**独立设计理念（Interaction Thesis）、情绪曲线与唯一高潮点（One Engineered Peak）、专属招牌小巧思（Signature Move）以及可打断的动效编舞**。

## 一站式解决的前端全链路任务

0. **Mode B — 零参考全量从零重构模式（`references/clean-slate-rebuild.md`）**：启动严格**视觉隔离防锚定协议**，不看旧截图、不继承旧布局/旧 CSS，只从代码中纯文本剥离《无头内容与能力清单》，以 Day-0 全新商业产品心态从零设计，通过反锚定自检后输出「保留接口层 + 彻底重写 UI 层」全量替换指令。
1. **Step -1（Mode A）— 代码摸底与多角色全状态实景采图（`references/live-browser-capture.md`）**：只读扫描路由/多身份工作台，申请非生产测试账号/额度权限，通过 `ego-browser`/Playwright/DevTools MCP 锁定 `1440×900` 采全套实景图与渲染探针（支持静态截图降级）。
2. **Step 0–1 — 目的调研与强制原图标注（`references/product-interrogation.md`）**：只问目的/动线/规模，在原图上叠加编号红框逐项诊断。
3. **Step 2 — 5 套零参考图工艺原型 + 三端角色分层（`references/master-archetypes.md`）**：含对外运营 **Archetype E（商业富视觉工坊）**、角色分层定调与 **全细节 1:1 保留原则**。
4. **Step 2.1 — 导演级视觉张力与破格构图法则（`references/director-visual-tension.md`）**：融合电影摄影（反差公理、明暗雕塑）、建筑美学（暗部托光、压缩—释放）与瑞士海报（8:1–10:1 极端尺度反差），提供 6 套非传统“一见钟情”首屏原型（`100svh` 全出血电影画幅、悬浮取景器操控坞、7:3 错位非对称）与反盒中套盒门禁。
5. **Step 2.2 & 2.3 — 设计理念、招牌小巧思与四层交互工程（`references/signature-craft-and-delight.md`、`references/interaction-engineering.md`）**：
   - **四层交互工程架构**：隐形交互细节铁律（`mousedown` 即时响应、列表零死区、主题切换防闪屏、离屏动画暂停）、滚动叙事与空间连续性（`Lenis + GSAP ScrollTrigger` 同帧同步、Shared-Element FLIP 形变）、直接操作物理手势与组件 **10 态完整状态机**，以及面向本地 AI 的开源交互原语选型表（`animate-ui` / `motion-primitives` / `magicui` / `cult-ui` / `react-bits` / `lenis` / `use-gesture`）。
   - 先立 **Interaction Thesis（物理隐喻/设计理念）**、**情绪曲线（Feeling Curve）** 与 **唯一高潮点（One Engineered Peak + 首屏独立先审门禁）**。
   - 强制结合业务原创 **1–2 个专属招牌小巧思（Required Signature Move）**，绝不拿普通 hover 敷衍。
   - 动态平衡三派动效视角（克制 × 精密 × 惊喜），落实**可打断动效编舞**与 8 种商业微交互配方（坐标弹簧滑移胶囊、机械数字翻牌、实时 A/B 对比推子、指针边框微光、SVG 自绘对勾、±4° 轻景深卡片、胶片微噪点、按钮原地状态变形）。
5. **Step 2.5 — 7 层商业级视觉数字资产管线**：
   - `references/visual-asset-pipeline.md`：Visual Asset Manifest 先行门禁、主体防裁切、叠字对比度遮罩与**中文商用安全字体矩阵**（T0/T1/T2）。
   - `references/icon-and-svg-system.md`：从零**原创分级图标库**（8 种商业风格、样张先行验收、光学填充 Active 态、透明挖空）+ 双主题**微缩 UI 产品插画（Spot SVG）**（`--il-*` 变量、唯一 ID 防冲突）。
   - `references/brand-motion-and-3d.md`：品牌 Logo 矢量工艺（单色/16px 测试）、Logo 动态描边入场、悬停预览/声波/AI 生成态动效、CSS 3D 聚光/单实例 WebGL 预算与表面材质层。
6. **Step 3–5 — 全细节可交互原型、双脚本自动扫雷与改后视觉验收门禁**：
   - 内置零依赖 Python 3 双门禁：**`scripts/slop_audit.py`** + **`scripts/asset_audit.py`**。
   - 定稿后输出本地 AI 改造指令与强制执行的**改后实景浏览器验收门禁**。

## 安装与更新

```bash
# Claude Code（全局）
git clone https://github.com/hengruiYchuan/frontend-redesign-architect.git ~/.claude/skills/frontend-redesign-architect

# Codex / 通用 Agent Skills 目录（全局）
git clone https://github.com/hengruiYchuan/frontend-redesign-architect.git ~/.agents/skills/frontend-redesign-architect

# 更新已有安装
git -C ~/.claude/skills/frontend-redesign-architect pull origin main
```

## 开源协议

MIT
