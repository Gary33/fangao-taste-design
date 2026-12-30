---
name: fangao-taste-design
description: >-
  高品味 UI/UX 重构与移动端优先设计系统 Skill v3.2（5 套严选内置风格库：looseleaf 手写纸质感 /
  sunny-giggle 温暖儿童 / storybook-meadow 缤纷多彩 / mint-breeze 蓝绿清爽 / dreamy-forest 梦幻森林 +
  通用 8 维风格规范补全引擎 + 全风格自动打包与 WCAG 质检脚本 + Looseleaf 全量真实笔触/矢量资产/手绘图表/趣味微件 +
  99% 移动端人体工学锁死 + 零按钮漂移 + 零页内刷新闪烁 + 6 类语义微动效 + 架构优先与防御性文案清零）。
  当用户需要优化界面设计、应用已收录的 5 套精选风格或按新参考图全站改版、制作 K12 学习卡/绘本/互动微应用、
  重构拥挤平铺的页面层级、清理防御性废话文案，或沉淀新的精选风格规范时激活。
---

# Fangao Taste Design v3.2 — 5 套严选内置风格、通用规范引擎与移动端零闪烁架构

本 Skill 采用 **「三层正交架构」**，确保高审美、强一致与丝滑工程体验同时成立：
1. **不可变物理与交互底座**：信息四级分层 + 防御性文案清零 + [99% 移动端人体工学与零漂移按钮](./references/mobile-ergonomics.md) + [零闪烁局部 DOM 更新与 6 类语义动效](./references/motion-and-rendering.md)。
2. **通用 8 维风格规范引擎**：[theme-spec-architecture.md](./references/theme-spec-architecture.md)（T0–T3 四层令牌、颜色一色一职与装饰隔离、五态结构化反馈、有色短影、装饰/布局解耦与确定性种子、`calm` 降噪档、统一动效总开关与 WCAG 对比度门禁）。**哪怕新参考图只有局部截图，也强制按此 8 维自动补全到同等完成度。**
3. **5 套严选内置风格库（开箱即用，全量通过 WCAG AA/AAA 校准）**：详见 [themes/INDEX.md](./themes/INDEX.md)：
   - **#1 [`looseleaf`](./themes/looseleaf.md)**（手写纸质感 — 鼠尾草亚麻书桌 + 冷压/索引纸 + 全量笔触/美术/图表/微件引擎）
   - **#2 [`sunny-giggle`](./themes/sunny-giggle.md)**（温暖儿童 — 向日葵暖阳画布 + 奶油白厚圆角卡 + 可可棕墨 + 暖橘红胶囊主钮）
   - **#3 [`storybook-meadow`](./themes/storybook-meadow.md)**（缤纷多彩 — 晴空水彩蓝画布 + 天蓝双框奶油画纸 + 光泽草绿立体主钮）
   - **#4 [`mint-breeze`](./themes/mint-breeze.md)**（蓝绿清爽 — 冰青薄荷微渐变 + 澄澈雾白发丝边卡 + 曜石黑极简胶囊主钮）
   - **#5 [`dreamy-forest`](./themes/dreamy-forest.md)**（梦幻森林 — 樱花奶霜画布 + 珍珠奶白双霜边卡 + 草莓玫瑰主钮 + 五色马卡龙瓷砖）

---

## 核心优先级铁律（不可违背）

1. **第一优先级（不可变物理与架构底座）**：
   - IA 四级分层 + 防御性文字清零；
   - `375px / 390px` 移动端人体工学锁死（正文 `≥ 14px`、主钮 `52px`、所有可点控件 `≥ 44px`、零按钮文字/图标漂移）；
   - 持久壳层不重绘 + 页内微交互严禁整页 `innerHTML` 刷新闪烁 + 6 类语义动效。
2. **第二优先级（视觉风格权威 + 8 维自动补全）**：
   - 指定了 5 套精选风格之一 → 100% 严格遵循对应 `themes/<slug>.md` 的令牌、预制资产与风格红线（House Rules）；
   - 提供了新参考图或参考仓库 → 先提取参考图 DNA，再强制用 [theme-spec-architecture.md](./references/theme-spec-architecture.md) 补全缺失的交互态、对比度、阴影基色、`calm` 降噪档与子页迁移规则；
   - **绝不自作主张编造粗制滥造的默认皮肤**；若未指定风格且无参考图，按 [themes/INDEX.md](./themes/INDEX.md) 的场景选型速查表向用户推荐最匹配的一套，或请用户点选。

> 实战 IA 重构样板与 20+ 防御文案清零词典见 [redesign-playbooks.md](./references/redesign-playbooks.md)；项目级设计文档模板见 [resources/DESIGN.md](./resources/DESIGN.md)。

---

## 端到端五步执行闭环（强制门禁，严禁跳步）

### Phase 0：全量页面与视图盘点（存量改造强制前置）
在改第一行代码前，扫描完整项目范围（所有路由/页面/视图、共享顶栏与底栏、基础原语、弹窗/抽屉/Tab/完成态/空错态），建立 **《全局改造覆盖矩阵》**，绝不允许只看首页就开工。

### Phase 1：信息四级分层重构（IA First — 先拆层，再美化）
禁止在拥挤平铺的一级页面上直接换色。对每个模块逐一归类：
- **L1 一级常驻层**：仅保留当前核心焦点 + 唯一 Primary CTA（`≤ 1` 个）；单卡片高信号字段 `≤ 3–5` 个。
- **L2 二级按需层**：目录索引、多维筛选、搜索、统计账本、图鉴收集下沉至独立 Tab / 抽屉 / 子页，**密集视图自动开启 `data-density="calm"`**。
- **L3 三级低频/专家层**：重置记录、数据管理、高级设置收进 `<details>` 折叠区 / `⋯` 菜单 / 二次确认弹窗。
- **L0 淘汰层**：复读标题的废话、装饰垃圾、全部防御性文字。

### Phase 2：防御性文字清零机制（Zero Defensive Copy Protocol）
对每句非数据静态文案执行三问删词法，清零 6 类黑名单：复读副标题、保姆式操作指南（`点击翻面`、`答对自动进入下一题`）、常驻黄蓝提示横幅、免责/本地存储废话、冗长表单占位字、啰嗦空状态。仅保留真实业务报错、高危操作二次确认与真实教学纠错提示。

### Phase 3：风格装载 / 8 维补全与按需资产打包
1. **已收录 `looseleaf`**：加载 [themes/looseleaf.md](./themes/looseleaf.md) 与 [looseleaf-catalog.md](./references/looseleaf-catalog.md)，使用 `scripts/looseleaf_bundle.py` 按需抽取打包纸纹、字体、真实笔触引擎、页面实际用到的原生手绘 Icon/Doodle/Sticker/Scene 及可选图表/微件，**严禁手写简版 SVG 替代已有内置图标**；
2. **已收录 `sunny-giggle` / `storybook-meadow` / `mint-breeze` / `dreamy-forest`**：加载对应 `themes/<slug>.md`，运行 `python3 scripts/theme_bundle.py --theme <slug>` 抽取标准移动端底座 + 校准 T0–T3 令牌与五态原语 CSS，并按该主题的图标/卡片签名规范（双框、马卡龙瓷砖、等宽单线等）落地；
3. **新参考素材**：严格按 [theme-spec-architecture.md](./references/theme-spec-architecture.md) 补全 T0–T3 令牌、颜色职责、有色短影、五态反馈、`calm` 档与 House Rules，并用公式校核 WCAG AA 对比度；
4. **零运行时滤镜、零系统 Emoji**：材质一律使用预烘焙无缝轻纹理或纯 CSS 渐变/线网（禁止 `feTurbulence` / `feGaussianBlur`）；小图标统一使用风格匹配矢量 SVG（绝不混入系统 Emoji）；需要专属角色插画时调用 AI 生图并抠透明压 WebP。

### Phase 4：移动端锁定底座 + 零闪烁局部更新落地
严格按 **4 层构建顺序**（T0–T3 令牌与移动端底座 → 持久壳层与零漂移原语 → 逐视图改造 → 弹窗/完成/空错态收口），落实三大工程硬门槛：
- **门槛 A（移动端锁死）**：`375px / 390px` 基准、桌面端居中 `max-width: 440px–480px`、`100dvh` + `safe-area-inset`、正文 `≥ 14px`、主钮 `52px`、所有可点控件 `≥ 44px`、含底栏页面 `padding-bottom ≥ 96px`。
- **门槛 B（零漂移 + 装饰解耦）**：按钮定高、`line-height: 1`、`white-space: nowrap`、显式图标宽高、垂直图文 Grid 定槽、`:active` 仅改 `transform`/`box-shadow`；装饰 SVG 一律 `pointer-events: none; aria-hidden="true"` 且**纸斜字不斜**；所有有机微偏使用**确定性种子（Seeded PRNG）**。
- **门槛 C（零闪烁局部更新 + 6 类语义动效）**：持久壳层仅挂载一次；页内微交互（翻卡、评分、加减、滑块、搜索、筛选、音效）严禁重建整页容器；统一由 `--motion: 1 | 0` 控制物理时长与 `prefers-reduced-motion` 降级。

### Phase 5：全量自动化门禁与真机尺寸验收（Zero-Miss Audit Gate）
交付前必须全部核验通过：
1. **覆盖矩阵 100% 核销**；
2. **一键自动化门禁扫描**：
   - 通用 5 风格全量扫描：`python3 scripts/audit_theme.py <目标文件.html>`（支持 `--theme auto|looseleaf|sunny-giggle|storybook-meadow|mint-breeze|dreamy-forest`，自动核验 `node --check`、`0` Emoji、`0` 纯黑 `#000000`、`0` `Inter`/`100vh`、`0` `feTurbulence`/`feGaussianBlur`、`0` `Math.random()`、主题专属 House Rules、防御文案，以及全套 WCAG 2.1 对比度配对）；
   - `looseleaf` 专项 70 组对比度深检：`python3 scripts/audit_looseleaf.py <目标文件.html>`；
3. **WCAG 对比度自检**：正文/按钮文字 `≥ 4.5:1`，图形/焦点环 `≥ 3:1`；
4. **移动端真机尺寸（`390×844`）交互实测**：`0` 控制台报错、`0` 横向溢出、所有按钮 `≥ 44px` 且零漂移、所有页内交互零整页闪烁，并保留清晰视觉核验。
