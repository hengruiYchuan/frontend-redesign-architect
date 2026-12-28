# frontend-redesign-architect

[English](./README.md) | 简体中文

面向 Claude Code、Codex、Cursor、Gemini 等编程 Agent 的**一站式前端 UI/UX 重构与商业视觉数字资产**开源技能包——全程不直接修改你的本地业务源码。

> **核心理念**：一个真实商业化前端 = **50% 布局与交互代码 + 50% 视觉数字资产**。本技能绝不盲从原截图的烂骨架，绝不拿“素白工具风”敷衍对外运营产品，也绝不用灰底占位框和全站单色细线图标糊弄视觉质感。

## 一站式解决的前端全链路任务

1. **Step -1 — 代码摸底与多角色全状态实景采图（`references/live-browser-capture.md`）**
   - 只读扫描项目路由、多身份角色（普通用户 / 代理分销 / 管理员 / 第三方工作人员工作台）与关键页面状态。
   - 初始化测试账号或调整测试额度前，强制确认非生产环境并向用户申请权限。
   - 工具无关（支持 `ego-browser`、Playwright、Chrome DevTools MCP），锁定 `1440×900`（`dpr=1`）采全套实景图与轻量 JS 渲染探针；无浏览器工具时自动降级为静态截图模式。
2. **Step 0 — 目的调研与旧骨架审查（`references/product-interrogation.md`）**
   - 只问「真实目的、高频动线与数据规模」，绝不把抽屉还是表格这类设计选择题甩给用户。
3. **Step 1 — 强制原图标注与逐组件缺陷诊断**
   - 在实景/上传原图上叠加带编号的缺陷标注框，逐项拆解结构、交互、视觉与视觉资产缺口。
4. **Step 2 — 5 套零参考图 9 分工艺原型 + 多端角色分层（`references/master-archetypes.md`）**
   - 包含面向对外运营与小程序级质感的 **Archetype E（Commercial Visual Studio 商业富视觉工坊）**，按 C 端 / 代理端 / 管理后台自动分层定调，并严格遵守 **Full-Detail Fidelity Rule（全细节 1:1 保留原则）**。
5. **Step 2.5 — 7 层商业级视觉数字资产管线（全新核心升级）**
   - **`references/visual-asset-pipeline.md`**：写页面前强制输出 *Visual Asset Manifest*；规范图文融合裁切安全区（`object-position`）、叠字渐变遮罩对比度、从真实资产取色，以及**中文商用安全字体矩阵**（T0/T1/T2 授权分级、英文字体前置混排、禁中文假斜体）。
   - **`references/icon-and-svg-system.md`**：**从零原创图标库**（支持双色 Duotone、轻 3D 渐变、光泽应用标等 8 种商业风格；分级图标策略；样张先行深浅对比验收；光学填充 Active 态；透明挖空防深色穿帮）+ **统一家族微缩 UI 产品插画（Spot SVG）**（8 种抽象界面构图、绑定 `--il-*` CSS 变量自动适配深浅主题、同页唯一 ID 防冲突）。
   - **`references/brand-motion-and-3d.md`**：**品牌 Logo 矢量工艺**（单色剪影测试 + 16px Favicon 测试）、**Logo 动态入场**（SVG 路径描边与错峰组装）、**商业级有目的动效**（悬停静音预览、声波律动、AI 生成流光骨架）、**轻量 3D 视效**（CSS 3D 景深聚光、单上下文 WebGL 性能预算与 `prefers-reduced-motion` 降级）以及噪点/点阵表面材质层。
6. **Step 3–5 — 全细节可交互原型、双脚本自动扫雷与改后视觉验收门禁**
   - 交付完整保留真实业务细节的交互式单文件 HTML 原型。
   - 内置**两道零依赖 Python 3 自动校验门禁**：
     - `scripts/slop_audit.py`：拦截 AI 味、裸色值、蓝紫渐变、违规动画与无障碍缺失。
     - `scripts/asset_audit.py`：拦截多内联 SVG 重复 ID 冲突、小图标假白色挖空、占位死链图、缺失 `prefers-reduced-motion`、多 WebGL 上下文及中文字体栈/假斜体风险。
   - 定稿后输出可直接复制给本地编程 AI 的改造指令，并附带强制执行的**改后实景浏览器验收门禁**。

## 目录结构

```text
frontend-redesign-architect/
├── SKILL.md                             # 一站式主流程与渐进式模块路由
├── README.md                            # 英文文档
├── README.zh-CN.md                      # 简体中文文档
├── LICENSE                              # MIT 开源协议
├── references/
│   ├── live-browser-capture.md          # Step -1 代码摸底、多角色实景采图与改后视觉验收门禁
│   ├── product-interrogation.md         # Step 0 目的调研与交互逻辑硬门禁
│   ├── master-archetypes.md             # 5 套零参考图 9 分工艺原型（含商业富视觉）与三端分层
│   ├── visual-asset-pipeline.md         # 7 层商业视觉资产管线、图文融合安全区与中文商用字体矩阵
│   ├── icon-and-svg-system.md           # 从零原创图标库与双主题微缩 UI 产品插画（Spot SVG）
│   ├── brand-motion-and-3d.md           # 品牌/动态 Logo、商业动效、轻量 3D 视效与表面材质层
│   ├── anti-slop-floor.md               # 反 AI 味底线、表面阶梯、物理双层阴影与同心圆角
│   └── craft-and-states.md              # 倒 L 折叠壳层、⌘K 命令面板、千条规模与 React Bits 指南
└── scripts/
    ├── slop_audit.py                    # 可执行反 AI 味扫雷脚本（Python 3，零依赖）
    └── asset_audit.py                   # 可执行视觉资产与 SVG 校验脚本（Python 3，零依赖）
```

## 安装与更新

按你使用的本地 Agent 克隆到对应 skills 目录即可：

```bash
# Claude Code（全局）
git clone https://github.com/hengruiYchuan/frontend-redesign-architect.git ~/.claude/skills/frontend-redesign-architect

# Codex / 通用 Agent Skills 目录（全局）
git clone https://github.com/hengruiYchuan/frontend-redesign-architect.git ~/.agents/skills/frontend-redesign-architect

# 项目级（Cursor / Claude Code，在项目根目录执行）
git clone https://github.com/hengruiYchuan/frontend-redesign-architect.git .claude/skills/frontend-redesign-architect
```

更新已有安装：

```bash
git -C ~/.claude/skills/frontend-redesign-architect pull origin main
```

## 运行自动校验脚本

```bash
python3 scripts/slop_audit.py path/to/prototype.html
python3 scripts/asset_audit.py path/to/prototype.html
```

## 开源协议

MIT
