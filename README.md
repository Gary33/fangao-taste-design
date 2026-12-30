# Fangao Taste Design v3.2

高品味 UI/UX 重构与移动端优先设计系统 Skill（单目录约 1.4 MB，零 `node_modules`，零外部运行时依赖）。

## 核心能力

- **三层正交架构**：信息四级分层（IA First）+ 防御性废话文案清零 + 99% 移动端人体工学锁死（`44px`/`52px` 触控、零按钮漂移）+ 零整页闪烁局部更新 + 6 类语义微动效。
- **通用 8 维风格规范补全引擎**：详见 [references/theme-spec-architecture.md](./references/theme-spec-architecture.md)，即使仅给局部参考图也能补齐完整令牌、五态反馈、`calm` 降噪档与 WCAG 门禁。
- **5 套严选内置风格**（均已通过 WCAG 2.1 AA/AAA 对比度校准，详见 [themes/INDEX.md](./themes/INDEX.md)）：
  1. `looseleaf`（手写纸质感）— 鼠尾草亚麻书桌 + 预烘焙纸纹 + 真实笔触颗粒引擎 + 160 手绘图标/涂鸦/贴纸/场景/吉祥物 + 手绘图表 + 趣味微件
  2. `sunny-giggle`（温暖儿童）— 向日葵暖阳画布 + 奶油白厚圆角卡 + 可可棕墨 + 暖橘红胶囊主钮
  3. `storybook-meadow`（缤纷多彩）— 晴空水彩蓝画布 + 天蓝双框奶油画纸 + 光泽草绿糖果主钮
  4. `mint-breeze`（蓝绿清爽）— 冰青薄荷微渐变 + 澄澈雾白发丝边卡 + 曜石黑极简主钮
  5. `dreamy-forest`（梦幻森林）— 樱花奶霜画布 + 珍珠奶白双霜边卡 + 草莓玫瑰主钮 + 五色马卡龙瓷砖
- **全风格打包与自动化质检脚本**：
  - `scripts/theme_bundle.py`：一键抽取移动端底座与 4 套 CSS 主题令牌包
  - `scripts/looseleaf_bundle.py`：按需打包 Looseleaf 纸纹、字体、笔触与原生矢量资产
  - `scripts/audit_theme.py` / `scripts/audit_looseleaf.py`：自动检查 0 Emoji、0 纯黑、0 `Inter`/`100vh`、0 运行时滤镜、WCAG 2.1 对比度与 JS 语法

---

## 团队成员安装方式

> 本仓库为私有仓库，使用前需先由仓库管理员在 GitHub 仓库 `Settings -> Collaborators` 中添加你的 GitHub 账号并接受邀请。

### 方式 1：全局安装（所有项目通用，推荐）

将仓库克隆到你所用 AI 工具的全局 `skills` 目录下即可自动生效：

```bash
# 通用 Agent Skills 标准路径（支持绝大多数兼容 Agent Skills 规范的工具）
git clone https://github.com/Gary33/fangao-taste-design.git ~/.agents/skills/fangao-taste-design
```

如果你的工具读取的是其他全局目录（如 `~/.claude/skills/` 或 `~/.gemini/config/skills/`），将目标目录替换即可。

### 方式 2：单项目内嵌（团队随代码仓库共享）

```bash
git clone https://github.com/Gary33/fangao-taste-design.git .agents/skills/fangao-taste-design
```

### 日常获取最新版本

```bash
cd ~/.agents/skills/fangao-taste-design && git pull
```

---

## 日常使用示例

安装后，在对话中直接点名风格即可触发：

- 「用 `fangao-taste-design` 的 `sunny-giggle`（温暖儿童）风格重构这个口算卡 HTML」
- 「按 `fangao-taste-design` 的 `looseleaf`（手写纸质感）优化这个初中知识闪卡页面」
- 「用 `fangao-taste-design` 的 `mint-breeze` 做一个移动端错题复盘页，列表页走 `calm` 档」
- 「用 `fangao-taste-design` 检查并清理这个页面的防御性废话文案，顺便跑一下 `audit_theme.py` 质检」

---

## 目录结构

```text
fangao-taste-design/
├── SKILL.md                  # Skill 入口与五步执行门禁
├── themes/                   # 5 套严选风格规范与选型索引
├── assets/
│   ├── manifest.json         # 全量资产清单
│   ├── themes/               # 移动端共享底座 + 4 套主题 CSS 令牌包
│   └── looseleaf/            # Looseleaf MIT 纸纹、字体、笔触/美术/图表/微件引擎
├── references/               # 8 维规范引擎、移动端人体工学、零闪烁动效、重构样板
├── resources/DESIGN.md       # 项目级设计文档模板
└── scripts/                  # 按需打包脚本与自动化 WCAG/红线质检脚本
```
