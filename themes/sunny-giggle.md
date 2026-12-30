# Theme Preset #2: `sunny-giggle`（温暖儿童 · 暖阳童趣绘本）

> **设计定位**：阳光暖黄画布上的圆润绘本学习乐园。零纯黑、零冰冷灰，全站用可可暖棕墨水、奶油白厚圆角卡片与高活力橘红/钴蓝双焦点驱动儿童主动探索，原生融合 `fangao-taste-design` 的 **99% 移动端人体工学锁死、零按钮漂移与零闪烁局部渲染底座**。

---

## 一、核心世界观（一条隐喻统领全站）

**「阳光晒暖的厚纸板绘本游乐场」**
- **画布（Backdrop）**：明亮向日葵黄（`#FFD733`）作为聚焦舞台底布；密集列表/数据页自动切入柔和淡奶油黄（`#FFF8DC`），保持暖意且不刺眼。
- **承载面（Surfaces）**：温和奶白纸板卡（`#FFFDEE`）搭配暖杏浅黄次级瓦片（`#FFF5D0`），圆角饱满（`20px–24px`），所有边线与阴影统一带暖可可棕底调（`--shade-rgb: 112 70 25`）。
- **视觉锚点（Focal Points）**：可可棕正文稳住阅读基线；唯一主行动按钮用高辨识暖橘红胶囊（`#CC3C18`，AA `4.97:1`）；选中态/音频进度条/聚焦状态用鲜明钴蓝（`#0056EE`）与柠檬奶黄扫底（`#FFF0B3`）清晰区分“系统信息 vs 当前选中”。

**最适用场景**：幼小衔接 / 小学低年级英语启蒙、绘本跟读、口算闯关、字母与拼读互动卡、亲子成长打卡。

---

## 二、T0–T3 完整语义令牌（已通过 WCAG 2.1 AA/AAA 核验）

可复用样式文件：`assets/themes/sunny-giggle.css`（挂载 `data-theme="sunny-giggle"` 即生效）。

```css
:root[data-theme="sunny-giggle"],
[data-theme="sunny-giggle"] {
  /* === T0: 材质原生色板 === */
  --sg-sun: #FFD733;              /* 暖阳主画布（聚焦态舞台底布） */
  --sg-sun-calm: #FFF8DC;         /* 柔和奶油黄画布（calm 密集列表/统计底布） */
  --sg-cream: #FFFDEE;            /* 奶油白主卡面 */
  --sg-butter: #FFF5D0;           /* 暖杏浅黄次级表面（KPI 瓷砖 / 音频条底槽） */
  --sg-honey-border: #EDD899;     /* 暖金细描边 */
  --sg-cocoa: #5C3712;            /* 深可可主墨水（AAA 10.22:1 on cream） */
  --sg-cocoa-soft: #704619;       /* 暖棕次级标题/图标线条（AAA 7.96:1） */
  --sg-cocoa-sub: #835527;        /* 辅助注脚文字（AA 6.24:1） */
  --sg-caramel-line: #B9885A;     /* 装饰线条 / 图标弱色 / 输入框静息线（禁写小正文） */
  --sg-cobalt: #0056EE;           /* 交互钴蓝：焦点环、激活态边框、选中课程卡、进度条 */
  --sg-coral-cta: #CC3C18;        /* 校准暖橘红主钮（配纯白/奶白字 4.97:1 AA） */
  --sg-coral-hover: #DF4822;      /* 悬停提亮 */
  --sg-coral-press: #A82E10;      /* 压实深橘红 */
  --sg-select: #FFF0B3;           /* 暖黄荧光扫底（深可可字 9.14:1 AAA） */
  --sg-ok: #0D8043;               /* 翠绿通过色（4.91:1 AA on cream） */
  --sg-ok-soft: #E3F7EC;          /* 通过浅绿底 */
  --sg-danger: #C62828;           /* 暖红纠错色（5.50:1 AA on cream） */
  --sg-danger-soft: #FDEAE8;      /* 纠错浅红底 */

  /* 装饰隔离色板（仅限图表柱条、吉祥物贴纸、波浪徽章、插画点缀，严禁作正文/普钮底色） */
  --sg-deco-coral: #FF5D36;
  --sg-deco-amber: #FFB800;
  --sg-deco-emerald: #10B05C;
  --sg-deco-sky: #3B82F6;
  --sg-deco-lilac: #9B6BFF;
  --sg-deco-orange: #F28C48;

  /* 有色暖棕阴影三元组（严禁纯黑/冷灰） */
  --shade-rgb: 112 70 25;

  /* === T1: 语义角色映射（组件唯一允许读取层） === */
  --bg: var(--sg-sun);
  --bg-calm: var(--sg-sun-calm);
  --surface: var(--sg-cream);
  --surface-elevated: #FFFFFF;
  --surface-muted: var(--sg-butter);
  --ink: var(--sg-cocoa);
  --ink-2: var(--sg-cocoa-soft);
  --ink-sub: var(--sg-cocoa-sub);
  --interactive: var(--sg-cobalt);
  --primary: var(--sg-coral-cta);
  --primary-hover: var(--sg-coral-hover);
  --primary-press: var(--sg-coral-press);
  --primary-fg: #FFFFFF;
  --highlight: var(--sg-select);
  --ok: var(--sg-ok);
  --ok-bg: var(--sg-ok-soft);
  --danger: var(--sg-danger);
  --danger-bg: var(--sg-danger-soft);
  --border: var(--sg-honey-border);
  --border-strong: var(--sg-caramel-line);
  --focus: var(--sg-cobalt);

  /* === T2: 风格匠心旋钮 === */
  --radius-card: 22px;
  --radius-tile: 16px;
  --radius-control: 14px;
  --radius-pill: 999px;
  --craft-tilt-max: 1.5deg;
  --craft-wobble: 1;
  --craft-offset: 2px;
  --shadow-k: 1;
  --shadow-hair: 0 1px 2px rgb(var(--shade-rgb) / calc(0.12 * var(--shadow-k)));
  --shadow-slip: 0 2px 0 rgb(var(--shade-rgb) / calc(0.14 * var(--shadow-k))), 0 4px 10px -4px rgb(var(--shade-rgb) / calc(0.18 * var(--shadow-k)));
  --shadow-card: 0 2px 4px rgb(var(--shade-rgb) / calc(0.10 * var(--shadow-k))), 0 10px 20px -10px rgb(var(--shade-rgb) / calc(0.22 * var(--shadow-k)));
  --shadow-lift: 0 4px 10px rgb(var(--shade-rgb) / calc(0.14 * var(--shadow-k))), 0 16px 28px -10px rgb(var(--shade-rgb) / calc(0.26 * var(--shadow-k)));

  /* === T3: 字体栈与动效时钟 === */
  --font-display: "Fredoka", "Nunito", "PingFang SC", "Hiragino Sans GB", "HarmonyOS Sans SC", "YouYuan", rounded, sans-serif;
  --font-body: "Nunito", "PingFang SC", "HarmonyOS Sans SC", "Hiragino Sans GB", -apple-system, sans-serif;
  --font-mono: "Fredoka", ui-rounded, ui-monospace, monospace;
}
```

### 自动化 WCAG 2.1 对比度实测账本

| 配对角色 | 前景 / 背景 | 实测对比度 | 标准门禁 | 状态 |
|---|---|---|---|---|
| 主正文 / 奶油卡面 | `#5C3712` / `#FFFDEE` | **10.22:1** | ≥ 7.0:1 (AAA) | PASS |
| 次级标题 / 奶油卡面 | `#704619` / `#FFFDEE` | **7.96:1** | ≥ 5.5:1 (AAA) | PASS |
| 辅助注脚 / 奶油卡面 | `#835527` / `#FFFDEE` | **6.24:1** | ≥ 4.5:1 (AA) | PASS |
| 交互钴蓝 / 奶油卡面 | `#0056EE` / `#FFFDEE` | **5.76:1** | ≥ 4.5:1 (AA) | PASS |
| 主钮白字 / 暖橘红主钮 | `#FFFFFF` / `#CC3C18` | **4.97:1** | ≥ 4.5:1 (AA) | PASS |
| 通过翠绿 / 奶油卡面 | `#0D8043` / `#FFFDEE` | **4.91:1** | ≥ 4.5:1 (AA) | PASS |
| 纠错暖红 / 奶油卡面 | `#C62828` / `#FFFDEE` | **5.50:1** | ≥ 4.5:1 (AA) | PASS |
| 主正文 / 荧光扫底 | `#5C3712` / `#FFF0B3` | **9.14:1** | ≥ 7.0:1 (AAA) | PASS |
| 主正文 / 暖阳画布 | `#5C3712` / `#FFD733` | **7.47:1** | ≥ 4.5:1 (AA) | PASS |
| 主正文 / 暖杏 KPI 砖 | `#5C3712` / `#FFF5D0` | **9.56:1** | ≥ 7.0:1 (AAA) | PASS |

---

## 三、材质表面体系（4 级承载面）

1. **L0 暖阳舞台底布（`--bg: #FFD733`）**：仅用于聚焦闪卡/单题闯关的页框外围，配合柔和顶光渐变 `linear-gradient(180deg, #FFE055 0%, #FFD733 100%)`，让奶油白卡片自然跳出。
2. **L1 奶油白主卡（`--surface: #FFFDEE`）**：`border: 1.5px solid #EDD899; border-radius: 22px; box-shadow: var(--shadow-card);`，承载一切阅读正文与学习任务。
3. **L2 暖杏次级瓦片（`--surface-muted: #FFF5D0`）**：用于 3 列 KPI 数字块、课程子条目与音频波形底槽，提供轻度分组层次，不额外加黑线。
4. **L3 钴蓝/奶油高亮卡**：当前正在播放或选中的单条课程允许采用钴蓝整卡高亮（`background: #0056EE; color: #FFFFFF;`），全屏最多同时存在 **1 张**。

---

## 四、字体与中文混排方案

- **标题与大数字（`--font-display`）**：圆润饱满的儿童绘本无衬线（英文 `Fredoka` / `Nunito` Heavy，中文 `PingFang SC` Semibold/Bold 或圆体回退），KPI 统计大数字 `32px–40px`、`font-weight: 800`、`tabular-nums`，可叠加暖红手绘下划线或荧光黄扫底高亮。
- **正文与按钮（`--font-body`）**：中文 `14.5px–16px`、行高 `1.55`、`letter-spacing: 0.01em`；按钮文字严格 `15px–16px`、`font-weight: 700`、`line-height: 1`、`white-space: nowrap`。

---

## 五、标志性组件与五态结构化配方

| 组件 | 视觉特征与五态结构变化 |
|---|---|
| **Primary CTA 胶囊钮** | `height: 52px; border-radius: 999px; background: #CC3C18; color: #FFF;` + 底部 `3px solid #9D290D` 实体触感底座；`hover` 提亮至 `#DF4822`；`active` `translateY(2px)` 且底座收至 `1px`（零漂移）；`focus-visible` 叠加 `3px solid #0056EE` 外环 + `2px` 偏移；`disabled` 切虚线暖棕框 + `#FFF5D0` 淡底。 |
| **Secondary 次级胶囊钮** | `min-height: 44px; background: #FFFDEE; border: 2px solid #EDD899; color: #5C3712;`，`hover` 边框切 `#0056EE` 钴蓝并轻浮 `-1px`。 |
| **分段胶囊 Tabs** | 置于 `#FFF5D0` 圆角底槽（`padding: 4px; border-radius: 999px`），选中项为 `#FFFDEE` 实体白胶囊 + 可可棕粗体 + 柔和暖影，切换用短滑动过渡。 |
| **输入框与搜索条** | 白色/奶白圆角槽（`height: 48px; border-radius: 14px; border: 1.5px solid #EDD899`），聚焦时边框转 `2px solid #0056EE` + `0 0 0 3px rgba(0, 86, 238, 0.14)`，光标 `caret-color: #0056EE`。 |
| **进度条 / 滑块** | `height: 10px` 暖杏底槽 + 橘黄斜纹或钴蓝填充条 + `24px` 太阳黄圆球滑块（带白边与暖棕短影），点击热区扩展至 `≥ 44px`。 |
| **波浪/气泡徽章与图标** | 图标采用 **`2.2px` 粗圆头可可棕描边（`#704619`）** 的双色友好简笔画（局部填充暖黄/橘红/钴蓝），搭配圆角几何大眼积木贴纸与波浪印章（`Great!`、`棒极了`）。 |

---

## 六、T2 匠心旋钮与 `calm` 降噪规则

当进入长目录、词表检索、历史记录等密集视图时，在容器上声明 `data-density="calm"`：
- 画布从 `#FFD733` 自动降噪为柔和奶油黄 `#FFF8DC`，避免大面积高饱和黄底导致视觉疲劳；
- `--craft-tilt-max: 0deg; --shadow-k: 0.55;`，隐藏装饰性几何大眼贴纸与漂浮角标；
- 列表行收紧为干净奶油白卡片 + `1px solid #F2E4B8` 分割线，保留可可棕高可读正文与圆角状态小圆点。

---

## 七、专属 6 类语义动效调校

沿用 [motion-and-rendering.md](../references/motion-and-rendering.md) 的 6 类动效，重点赋予「橡皮软糖回弹感」：
1. **Press（按压）**：`90ms` 底部实体厚边压实 + `translateY(2px)`；
2. **State Flip（Tab/开关）**：`180ms cubic-bezier(0.22, 1.2, 0.36, 1)` 轻弹滑动；
3. **Content Reveal（出题/翻面）**：`220ms` 局部内容轻弹浮现，绝不重载外层暖阳壳层；
4. **Reward Pop（答对庆祝）**：波浪绿徽章/星星脉冲 `260ms` 弹出 + 暖黄/橘红纸屑轻洒；
5. **Error Shake（纠错）**：`280ms` 轻水平微晃 `±4px` + 红框与图标提示；
6. **Reduced Motion**：`@media (prefers-reduced-motion: reduce)` 自动将 `--motion: 0`，所有动画直落终态。

---

## 八、主题专属 House Rules（绝对禁止红线）

1. **严禁纯黑与冷灰**：禁止 `#000000`、`#111827`、`#64748B` 及任何无色相纯黑阴影 `rgba(0,0,0,...)`，所有深色必须带可可暖棕底调。
2. **严禁尖锐直角卡片**：主卡片圆角不得小于 `16px`（与 `looseleaf` 纸张尖角形成清晰品类区分）。
3. **严禁直接拿未校准亮橘 `#FF5D36` 垫白字按钮**：`#FF5D36` 垫白字仅 `3.05:1`，主按钮底色必须使用校准色 `#CC3C18`（`4.97:1`），`#FF5D36` 仅用于纯装饰图形、图表柱与描边。
4. **严禁在密集长列表继续铺满高饱和 `#FFD733` 背景**：列表/统计页必须开启 `data-density="calm"` 切换至 `#FFF8DC`。
5. **严禁系统 Emoji 与运行时 SVG 滤镜**：全部图标用可可棕圆头矢量 SVG 或风格化定制插画，禁止 `feTurbulence` / `feGaussianBlur`。
