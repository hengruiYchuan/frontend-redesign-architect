# frontend-redesign-architect

[English](./README.md) | 简体中文

一个以「产品架构师 + 设计工程总监」视角主导前端 UI/UX 端到端重构的 AI Agent Skill——**无需外部参考图也能做出 9 分产品质感**，并且**不直接改动你本地的项目源码**。

专为消灭 AI 写前端时的四大通病而设计：
1. **廉价 AI 味（AI Slop）**：蓝紫渐变、霓虹玻璃拟态、卡片套卡片、同功能重复按钮、半屏死胡同抽屉。
2. **给烂骨架刷漆（Lipstick on a Bad Skeleton）**：盲目美化早期低质量 AI 画出来的三栏布局，数据一到 1,000+ 条立刻崩塌。
3. **拿“素白工具风”硬套对外商业站**：把面向外部客户/创作者的商业产品做得像内部测试后台，缺少图文融合的视觉冲击力与转化信任感，做不到**「第一眼惊艳 + 用起来好用」**。
4. **“代码全绿但用着怪怪的”假验收**：`lint`/`build` 全通过，但实际打开页面却出现字体未加载（Windows 回退锯齿宋体）、双竖线边框、侧栏硬切横跳或按钮被 `stopPropagation` 吞掉点不动。

## 核心工作流

1. **Step -1 — 代码摸底与多角色全状态实景采图（可选前置）**（`references/live-browser-capture.md`）
   - **先读代码再开浏览器**：只读扫描项目路由表、多身份入口（如普通用户端、管理员后台、第三方工作人员工作台）与页面状态，先列出《全站采图清单》，避免盲抓漏页。
   - **环境安全与权限门禁**：绝不擅自写库——先向用户确认当前为本地/测试环境，申请授权后按角色初始化测试账号，并在需要额度/余额才能展开的页面前询问是否允许加测试额度与演示数据，确保**截图覆盖全站所有角色与状态**。
   - **工具无关 + 渲染探针**：支持 `ego-browser`、Playwright MCP、Chrome DevTools MCP 等（无浏览器时自动降级为上传截图模式），锁定 `1440×900`（`dpr=1`）规避 Windows DPI 裁切，并顺手执行轻量 JS 探针（真实加载字体、横向溢出、重复控件、原生 `<select>`）。
2. **Step 0 — 目的调研与旧骨架审计**（`references/product-interrogation.md`）
   - 对现有页面做 5 大结构红旗扫描，**只问目的、高频动线与数据规模**，绝不把设计选择题甩给用户。
3. **Step 1 — 原图标注与逐组件缺陷诊断（必做，严禁跳过）**
   - 在实景/上传原图上叠加带编号与中文名称的标注框，结合渲染探针数据按第一性原理逐项给出「砍掉 / 合并 / 重构」决策。
4. **Step 2 — 5 大零参考图 9 分工艺原型与三端分层气质**（`references/master-archetypes.md`）
   - 内置 5 套经过顶级真实软件验证的工艺原型：*Precision Workbench*、*Editorial Studio*、*Analytical Clarity*、*Editorial Showcase*，以及专为对外运营/小程序级质感打造的 **Commercial Visual Studio（商业富视觉图文融合型）**。
   - 支持全栈项目**三端分层气质**（对外创作者/C 端走商业富视觉，代理/合作商工作台走明晰经营台，管理后台走高密度精密工作台）。
5. **Step 3 — 完整保留业务细节的可交互 HTML 原型**（`references/anti-slop-floor.md`、`references/craft-and-states.md`）
   - 严禁删减原项目真实业务流程与子模块；强制四级表面阶梯、物理双层阴影、同心圆角阶梯、全局严格互斥的侧栏折叠按钮，以及图文咬合的富媒体组件与实时画布预览。
6. **Step 4 — 自动扫雷 + 交互逻辑走查 + 真实渲染视觉自检**（`scripts/slop_audit.py`）
   - 交付原型前强制运行 `python3 scripts/slop_audit.py <prototype.html>` 并做逐路径交互点测。
7. **Step 5 — 本地编程 AI 改造指令 + 改后实景视觉验收门禁**
   - 原型定稿后，生成可直接发给 Claude Code / Cursor / Codex 的结构化改造指令，并附上强制性的**改后多角色实景复截与探针验收门禁**，形成首尾闭环。

## 仓库目录结构

```text
frontend-redesign-architect/
├── SKILL.md                             # 技能主指令与端到端工作流
├── references/
│   ├── live-browser-capture.md          # 代码摸底、多角色实景采图、JS 探针与改后验收门禁
│   ├── product-interrogation.md         # Step 0 目的调研铁律与交互逻辑硬门禁
│   ├── master-archetypes.md             # 5 套零参考图 9 分工艺原型（含商业富视觉与三端分层）
│   ├── anti-slop-floor.md               # 反 AI 味工程底线、物理光照与同心圆角法则
│   └── craft-and-states.md              # 动效物理、全状态与 React Bits 克制选型
├── scripts/
│   └── slop_audit.py                    # HTML 原型静态反 AI 味自动扫雷脚本
├── README.md                            # 英文说明文档
├── README.zh-CN.md                      # 简体中文说明文档
└── LICENSE
```

## 快速开始

### 给本地 Agent（Claude Code / Cursor / Codex / Gemini）安装
```bash
git clone https://github.com/hengruiYchuan/frontend-redesign-architect.git ~/.claude/skills/frontend-redesign-architect
```
也可以直接克隆到当前项目的 `.skills/` 或 `.agents/skills/` 目录中调用。

### 独立运行静态反 AI 味扫雷脚本
```bash
python3 scripts/slop_audit.py path/to/prototype.html
```

## 开源协议

MIT
