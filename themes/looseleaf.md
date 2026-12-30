# Theme Preset #1: `looseleaf`（手写纸质感 — 全量规范版）

> **权威参考来源**：完全继承开源设计系统 [kevintngo/looseleaf](https://github.com/kevintngo/looseleaf)（MIT License，123 组件规范）的核心设计哲学、颜色职责、纸张工艺、全套手绘文本标记、表单控件与质量红线，并原生融合 `fangao-taste-design` 的 **99% 移动端人体工学锁死、零按钮漂移与零闪烁局部渲染底座**。

---

## 一、核心世界观（一条隐喻统领全站）

**「一张整洁书桌上的活页笔记本」**
- **桌面（Desk）**：偏暗的鼠尾草绿亚麻书桌垫（`#a8c8bb`），让奶油纸张在上面自然浮现（对比度 `≥ 1.66:1`）。
- **纸张（Paper Stocks）**：每张纸都是「纸基色 + 预烘焙左上受光纸牙纹理 + 裁切边 + 温暖棕褐色短落影」。**纸张可轻斜（`≤ ±2°`），文字永远端正水平**。
- **笔具（Pens）**：在笔记本里颜色不是乱涂的——**每支笔代表“谁写的、干什么用”**。高饱和彩铅/贴纸色严格隔离在装饰层，真实阅读区永远冷静清晰。

---

## 二、T0–T3 完整语义令牌（已通过自动化 WCAG AA 核验）

```css
:root {
  /* === T0: 材质原生色板 === */
  --ll-desk: #a8c8bb;            /* 鼠尾草亚麻书桌垫 */
  --ll-desk-deep: #93b4a7;       /* 深桌垫外框 */
  --ll-paper: #f8f5ee;           /* 冷压奶油主纸（密集文字/列表/统计的唯一推荐底面） */
  --ll-paper-shade: #ece6da;     /* 次级纸面 / 未激活文件夹耳签 / 禁用底色 */
  --ll-slip: #fbf8f1;            /* 细牙便条纸（卡片背面 / 弹层 / 独立选项条） */
  --ll-card: #fbf6e9;            /* 索引卡片纸（单题聚焦闪卡正面：红顶线 + 轻蓝横线） */
  --ll-graph: #f4f7ef;           /* 方格/点阵浅绿纸（仅限稀疏控件或画布背景，禁垫密集文本！） */
  --ll-kraft: #dcc8a3;           /* 牛皮纸 */
  --ll-pad: #f8f2de;             /* 拍纸簿暖黄纸 */
  --ll-photo: #fffdf6;           /* 模切贴纸白边 / 相纸白（dieCut 贴纸必需！） */

  --ll-rule-blue: #8fb0d4;       /* 索引卡蓝横线（中文密集卡片需降透明至 42–48%） */
  --ll-rule-red: #d9776a;        /* 索引卡顶红线 / 装订边线 */
  --ll-check-rule: #7fa37c;      /* 方格纸绿细线 */

  /* 五色便利贴纸（用于核心锚点、KPI 卡片、评分便签、Toast） */
  --ll-sticky-yellow: #f7e38a;
  --ll-sticky-green: #cfe6a8;
  --ll-sticky-orange: #f7c08e;
  --ll-sticky-pink: #f6b8b0;
  --ll-sticky-blue: #bcd8f0;

  /* 七支功能笔（一色一职） */
  --ll-ink: #2a2420;             /* 深棕黑针管笔：正文、标题、手绘主框（14.06:1 on paper） */
  --ll-ink-soft: #4a423b;        /* 柔和次级墨水 */
  --ll-ink-muted: #4a433c;       /* 桌垫/纸面通用次级文字（desk 上 5.39:1 AA，paper 上 9.03:1 AAA） */
  --ll-ink-you: #2c4f9e;         /* 蓝钢笔（代表“你”）：链接、用户输入、光标、焦点环（7.09:1 on paper） */
  --ll-pencil: #6b6660;          /* 石墨铅笔：图框草线、次级图标 */
  --ll-pencil-text: #5a554e;     /* 铅笔注脚文字（仅限纸面：6.78:1 on paper，禁直接落绿桌垫） */
  --ll-pencil-mark: #8e887f;     /* 浅铅笔细线、分割线 */
  --ll-red: #c2412d;             /* 红铅笔：纠错、忘记、高危（4.72:1 on paper，须配斜纹或文字） */
  --ll-green: #3b7a4b;           /* 绿铅笔：通过、记住、已掌握（4.74:1 on paper） */
  --ll-marker: #df6b3c;          /* 陶土橘马克笔：全屏唯一主行动按钮填充（深墨字 = 4.60:1 AA） */
  --ll-orange-text: #a4502a;     /* 深橘墨文字（纸面橘色编号/标签） */
  --ll-hi: #f8dc4c;              /* 柠檬黄荧光笔：重点扫底、选中态、激活文件夹耳签 */
  --ll-hi-deep: #a87f0c;         /* 荧光笔深描边 */
  --ll-focus: #2c4f9e;           /* 蓝笔焦点外环 */
  --ll-selection-text: var(--ll-ink);

  /* 八支文具装饰色（严格隔离：仅用于贴纸、和纸胶带、徽章、图表填充，禁用于正文） */
  --ll-tomato: #e8483a; --ll-tangerine: #f59a2f; --ll-lemon: #fbd63a; --ll-grass: #5db85c;
  --ll-teal: #2fb1a3;   --ll-sky: #4aa8e8;       --ll-grape: #8f6fd6; --ll-bubblegum: #f38bb8;

  /* 胶带与有色暖棕阴影三元组（禁冷灰/纯黑阴影） */
  --ll-tape: rgb(230 214 172 / 0.72);
  --ll-tape-edge: rgb(148 128 92 / 0.45);
  --ll-shade: 58 44 30;
  --ll-hi-select: color-mix(in srgb, var(--ll-hi) 62%, transparent);

  /* === T2: 匠心旋钮与短落影栈 === */
  --ll-shadow-k: 1;
  --ll-tilt-max: 2deg;
  --ll-misreg-k: 1;
  --ll-sheet-radius: 1px;
  --ll-shadow-hair:   0 1px 1.5px rgb(var(--ll-shade) / calc(0.16 * var(--ll-shadow-k)));
  --ll-shadow-slip:   0 1px 1px rgb(var(--ll-shade) / calc(0.20 * var(--ll-shadow-k))), 0 4px 8px -3px rgb(var(--ll-shade) / calc(0.20 * var(--ll-shadow-k)));
  --ll-shadow-card:   0 1px 1.5px rgb(var(--ll-shade) / calc(0.20 * var(--ll-shadow-k))), 0 6px 11px -5px rgb(var(--ll-shade) / calc(0.24 * var(--ll-shadow-k)));
  --ll-shadow-paper:  0 1px 1.5px rgb(var(--ll-shade) / calc(0.20 * var(--ll-shadow-k))), 0 2px 5px -1px rgb(var(--ll-shade) / calc(0.10 * var(--ll-shadow-k))), 0 12px 22px -8px rgb(var(--ll-shade) / calc(0.20 * var(--ll-shadow-k)));
  --ll-shadow-sticky: 0 1px 1px rgb(var(--ll-shade) / calc(0.20 * var(--ll-shadow-k))), 0 9px 10px -7px rgb(var(--ll-shade) / calc(0.34 * var(--ll-shadow-k)));
  --ll-shadow-lift:   0 1px 1.5px rgb(var(--ll-shade) / calc(0.22 * var(--ll-shadow-k))), 0 10px 22px -6px rgb(var(--ll-shade) / calc(0.28 * var(--ll-shadow-k)));

  --ll-paper-light: linear-gradient(135deg, rgb(255 255 255 / 0.38), rgb(255 255 255 / 0) 42%, rgb(var(--ll-shade) / calc(0.035 * var(--ll-shadow-k))));
  --ll-desk-vignette: radial-gradient(ellipse 120% 100% at 50% 38%, transparent 54%, rgb(var(--ll-shade) / calc(0.08 * var(--ll-shadow-k))));

  /* === T3: 中英手写分级字体 + 动效总开关 === */
  --font-hand-ui: "Kevin Sans Hand", "YRDZST", "杨任东竹石体", "LXGW WenKai Screen", "LXGW WenKai", "Pangmenzhengdaoqingsongti", "Hannotate SC", "Kaiti SC", "STKaiti", cursive, sans-serif;
  --font-script:  "Kevin Sans Script", "YRDZST", "杨任东竹石体", "LXGW WenKai Screen", "LXGW WenKai", "Kaiti SC", "STKaiti", cursive, serif;
  --font-body:    "Kevin Sans Hand", "PingFang SC", "HarmonyOS Sans SC", "Hiragino Sans GB", -apple-system, sans-serif;
  --font-type:    "Kevin Sans Type", "PingFang SC", ui-monospace, monospace;

  --motion: 1;
  --ll-dur-press: calc(90ms * var(--motion));  --ll-dur-hover: calc(120ms * var(--motion));
  --ll-dur-fade:  calc(150ms * var(--motion)); --ll-dur-pop:   calc(180ms * var(--motion));
  --ll-dur-sheet: calc(300ms * var(--motion)); --ll-dur-drop:  calc(340ms * var(--motion));
  --ll-dur-toss:  calc(440ms * var(--motion)); --ll-dur-soak:  calc(520ms * var(--motion));
  --ll-ease-out: ease-out;
  --ll-ease-settle: cubic-bezier(0.2, 0.9, 0.25, 1.12);
  --ll-ease-pop:    cubic-bezier(0.2, 0.9, 0.3, 1.15);
  --ll-ease-dialog: cubic-bezier(0.2, 0.85, 0.25, 1.08);
}

[data-density="calm"] { --ll-tilt-max: 0deg; --ll-misreg-k: 0; }
```

---

## 三、中英手写字体分工与数字字号铁律（避免“割裂”或“难读”）

1. **必须使用手写体（`--font-hand-ui` / `--font-script`）的位置**：
   - 页面主标题、闪卡题干、卡片小标题；
   - **全部操作按钮与页签**：文件夹耳签（`今日 / 目录 / 统计`）、主按钮（`显示答案`）、筛选胶囊、次级操作钮（`练习` / `全部 5 课`）、3 档评分卡、双框橡皮印章（`待复习 / 已掌握`）；
   - 中文手写体推荐优先使用免费商用的 **`杨任东竹石体（YRDZST）`** 与开源 **`霞鹜文楷（LXGW WenKai Screen）`**——笔画端正清秀、像优等生手写笔记，小至 `14.5px` 依然清晰，彻底告别“英文字手写、中文按钮僵硬黑体”的割裂感。
2. **必须保持高可读暖感正文体（`--font-body`）的位置**：
   - 超过 2 行的长段解析正文、密集目录列表项（30+ 行标题与页码）、用户输入搜索框。
3. **统计卡片 / KPI 大数字铁律**：
   - 卡片内核心统计大数字**严禁使用小号 `font-type`**（因 `size-adjust: 84%` 会显得发虚偏小）；
   - 必须使用 **`font-family: var(--font-script); font-size: 38px–44px; font-weight: 700; line-height: 1; font-variant-numeric: tabular-nums;`**，并搭配对应功能笔颜色 + 手绘彩色下划线或柔和便利贴淡底，瞬间拉开信息层级！

---

## 四、纸张载体与密集阅读防花底铁律（Paper-Stock Density Pairing）

| 场景类型 | 允许使用的纸张载体 | 严禁项（反花底红线） |
|---|---|---|
| **密集目录 / 搜索列表 / 多行统计账本 / 长段落阅读** | **纯冷压奶油纸 `paper`（`#f8f5ee`）** 或 **细牙便条 `slip`（`#fbf8f1`）**，仅配极浅铅笔分隔线（`32%–38%` 透明） | **严禁在密集中文文字下方铺 `dot-grid` 点阵或 `graph` 绿色方格！**（点/网 + 虚线 + 汉字笔画叠加会导致严重视觉噪点） |
| **单题聚焦闪卡正面** | `index-card`（`#fbf6e9` + 顶红线 + 蓝横线），蓝横线透明度克制在 **`42%–48%`** 保证中文题干一眼聚焦 | 避免过深（>70%）蓝线切割汉字 |
| **稀疏装饰卡 / 极少控件小面板（≤3 个控件）** | 可用 `dot-grid` 或 `graph` 作为稀疏底衬（点/线透明度 ≤ `32%`），或在 `desk` 外框展示 | 严禁塞入 5 行以上密集列表 |
| **核心锚点 / KPI 卡 / Toast 通知** | `sticky-yellow / green / pink / blue` 便利贴纸（或淡色便利贴洗底），`::before` 轻倾 `≤ 1°` | 文字绝不随纸倾斜 |

---

## 五、全量 Looseleaf 原生引擎与按需打包工作流（v3.1 完整落地）

原仓库的**真实物理笔触引擎、全量矢量图标/插画库、手绘图表引擎、趣味微件与自动化质检脚本**已全部零依赖编译沉淀进本 Skill，**无需 React、无需 npm、无需外网**，可直接按需裁剪打进任何单文件 HTML！完整素材名称清单见 [looseleaf-catalog.md](../references/looseleaf-catalog.md)。

### 0. 一键按需打包 & 自动化质检命令（强烈推荐每次必用）
```bash
# 1) 搜索内置图标 / 涂鸦 / 贴纸 / 场景 / 吉祥物名称
python3 scripts/looseleaf_bundle.py --search audio

# 2) 按需裁剪打包（仅抽取本页用到的图标/素材，自动附带真实笔触与 5 张颗粒纹）
python3 scripts/looseleaf_bundle.py \
  --tokens --fonts --tiles linen,relief,slip,fibre,cloud \
  --icons volume-2,mic,book-open,chevron-left,chevron-right,arrow-right,x,check,star \
  --doodles sparkle --stickers stamp-approved --scenes empty-no-results \
  --charts --widgets --html-tags --out /tmp/looseleaf-embed.html

# 3) 生成完毕后一键执行 House Rules + WCAG AA 对比度 + JS 语法全量质检
python3 scripts/audit_looseleaf.py path/to/your-page.html
```

### 1. 真实物理笔触引擎（`assets/looseleaf/core-ink.js` -> `LooseleafInk` / `LooseleafCore`）
- **真实笔尖 + 5 张颗粒纹遮罩**：自动注入 `ll-felt / ll-marker / ll-graphite / ll-waxy / ll-stamp` SVG `<mask>`（`LooseleafInk.ensureDefs()`），还原真实毡尖笔收锋、铅笔纸牙断触、马克笔双道扫涂与轻度套印偏移（`misreg`），告别均匀等粗机械线。
- **开箱即用核心 API**：
  - `LooseleafInk.boxSvg({ w, h, variant: 'marker'|'secondary'|'outline'|'destructive'|'ghost'|'link', seed, density })`
  - `LooseleafInk.underlineSvg({ w, kind: 'single'|'double'|'wavy'|'scribble', tone, seed, draw })`
  - `LooseleafInk.circledSvg({ w, h, shape: 'circle'|'box'|'brackets', tone, seed, draw })`
  - `LooseleafInk.strikeSvg({ w, h, kind: 'single'|'double'|'cross', tone, seed, draw })`
  - `LooseleafInk.highlightSvg({ w, h, tone: 'yellow'|'pink'|'green'|'blue'|'orange'|'lilac'|'teal', cover: 'full'|'under', seed })`
  - `LooseleafInk.separatorSvg({ w, variant: 'pencil'|'dashed'|'wavy'|'dotted'|'tape'|'stitched'|'torn', seed })`
  - `LooseleafInk.switchSvg(...)` / `LooseleafInk.checkboxSvg(...)`
  - `LooseleafInk.typographyTiles`（5 条原版手绘排版线 / 引用条）

### 2. 全量原生矢量美术库（`assets/looseleaf/art-engine.js` + `art-data/*.json` -> `LooseleafArt`）
- **160 个手绘 UI 图标**（`LooseleafArt.icon('volume-2', { size: 20, tone: 'ui' })`，自带 `small`/`micro` 简化笔画与 Lucide 别名映射）
- **48 个手绘小涂鸦**（`LooseleafArt.doodle('star', { size: 48 })`）
- **96 个彩色模切贴纸**（`LooseleafArt.sticker('stamp-approved', { size: 110, shadow: true })`，自带白色模切边与短落影）
- **14 个空状态 / 结果插画场景**（`LooseleafArt.scene('empty-no-results', { size: 160 })`）
- **15 个铅笔吉祥物姿势**（`LooseleafArt.mascot(pose, { size: 84 })`）
- **动态橡皮印章 & 定制徽章**（`LooseleafArt.stamp('DONE', { shape: 'rect'|'round'|'oval', ink: 'green' })`、`LooseleafArt.badge('A+', { shape: 'seal', fill: 'lemon' })`）

### 3. 手绘数据图表引擎（`assets/looseleaf/charts-ink.js` -> `LooseleafCharts`）
- 全部采用铅笔/马克笔笔触 + 自动排线填充（`hatch / dots / cross / scribble`），零 React / 零图表库依赖，单行调用输出完整 `<svg>`：
  - `LooseleafCharts.xy({ w, h, kind: 'bar'|'line'|'area'|'scatter', xKey, rows, series, grid, notes, refs, bands })`
  - `LooseleafCharts.pie({ w, h, donut: true|false, items })`
  - `LooseleafCharts.radar({ w, h, axes, series })` / `.gauge({ value, min, max })` / `.radial({ items })`
  - `LooseleafCharts.spark({ values, variant: 'line'|'area'|'bar' })`
  - `LooseleafCharts.heat({ weeks, rows: [{ date, value }] })`（极适合学习打卡热力图）
  - `LooseleafCharts.tally({ rows: [{ name, count }] })`

### 4. 趣味微件与互动原语（`assets/looseleaf/widgets-ink.js` -> `LooseleafWidgets`）
- **纸片撒花庆祝**：`LooseleafWidgets.confettiBurst(host, { count: 28, duration: 1450 })`（6 种手绘纸片/星星/彩带物理落体，自动尊重 `--motion`）
- **手绘定格微颤**：`LooseleafWidgets.startBoil(renderFrame, { seed, fps: 6, frames: 3 })`
- **正字/竖杠计数**：`LooseleafWidgets.tallySvg(count, { height: 24, tone: 'blue' })`
- **页边花括号批注 / 手绘箭头 / 缎带横幅 / 10 种成就印章**：`marginBracketSvg` / `arrowSvg` / `ribbonSvg` / `sealSvg`（`scallop|starburst|rosette|medal|shield|plate|ticket|tag|ring|wax`）
- **交互式手写描红 / 草稿板**：`LooseleafWidgets.mountSketchpad(el, { width, height, tool: 'felt'|'brush'|'pencil'|'marker'|'highlighter'|'eraser', color, size, guideSvg, onChange })`

### 5. 3D 抬升翻卡与物理动效（`FlipCard` & Motion）
- 翻卡采用**先捏起离开桌面再旋转回落**（`ll-flip-lift` + `rotateY(180deg)`）；切卡用 `ll-drop`（纸张轻落桌面）；通知用 `ll-toss`（便利贴轻抛入场）；手绘下划线/圈注支持 `ll-draw`（`stroke-dashoffset: 1 → 0` 亲手画出）。

### 6. 预打包资产与脚本清单（MIT 许可）
- `assets/looseleaf/tiles/`: 7 张烘焙纸/桌布 PNG（`linen / relief / slip / fibre / cloud / mottle / kraft`）
- `assets/looseleaf/fonts/`: `KevinSans-Regular.woff2` / `KevinSans-Bold.woff2`
- `assets/looseleaf/`: `core-ink.js` / `art-engine.js` / `charts-ink.js` / `widgets-ink.js` / `art-data/*.json` / `ink-primitives.js`（兼容层）
- `scripts/`: `looseleaf_bundle.py`（按需打包与检索） / `audit_looseleaf.py`（自动化质检） / `contrast-pairs.json`（WCAG 对比度表）

---

## 六、Looseleaf 专属 House Rules（强制红线）

1. **严禁大圆角**：纸张圆角锁死 `1px–3px`，禁止 `border-radius: 16px / 24px / 999px` 塑料胶囊。
2. **严禁花底压密集字**：目录、搜索、长列表、多行统计严禁垫 `dot-grid` 或 `graph` 网格。
3. **严禁白字配陶土橘**：`--ll-marker` 按钮必须配深墨字（`#2a2420`，`4.6:1` AA）。
4. **严禁蓝字或浅铅笔字直接落绿桌垫**：蓝钢笔（`--ll-ink-you`）和 `--ll-pencil-text` 仅落纸面；桌垫上文字仅用 `--ll-ink` / `--ll-ink-soft` / `--ll-ink-muted`。
5. **严禁按钮用直 CSS 假下划线替代蓝笔链接**：手绘链接/重点强调使用真实确定性 `LooseleafInk.underlineSvg(...)`。
6. **严禁手写简版 SVG 替代已有内置手绘图标**：凡 `looseleaf-catalog.md` 中 160 个 Icon / 48 个 Doodle / 96 个 Sticker / 14 个 Scene 已涵盖的素材，一律通过 `scripts/looseleaf_bundle.py` 按需抽取并用 `LooseleafArt` 渲染。
7. **严禁运行时 `feTurbulence` / `feGaussianBlur`、严禁渲染期 `Math.random()`、严禁纯黑 `#000000` 与系统 Emoji**；交付前必跑 `python3 scripts/audit_looseleaf.py`。
