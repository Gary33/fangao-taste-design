# Theme Preset #4: `mint-breeze`（蓝绿清爽 · 晴空薄荷极简）

> **设计定位**：冰青到薄荷清风过渡的极简轻盈手记。通透雾白卡片、极细冰蓝描边、冷静石墨深炭墨水（`15.34:1` AAA）与高克制黑炭胶囊主按钮，专攻高阅读专注度与清爽无压感，原生融合 `fangao-taste-design` 的 **99% 移动端人体工学锁死、零按钮漂移与零闪烁局部渲染底座**。

---

## 一、核心世界观（一条隐喻统领全站）

**「清晨通风窗边的一本冰青薄荷微风手记」**
- **画布（Backdrop）**：柔和冰青薄荷斜向微渐变（`#D2F7F9 → #DFFAF2 → #EFFBFC`），自带呼吸空气感，久看不累；密集数据/记录页切入更克制的霜雾冰白（`#ECF9FB`）。
- **承载面（Surfaces）**：澄澈雾白玻璃纸卡（`#FFFFFF` / `#F8FEFF`），边缘仅用 `1px` 清透冰蓝发丝描边 + 轻盈冷青短影，绝不堆厚重边框。
- **对比哲学（Calm Authority）**：全屏唯一主行动按钮采用 **冷静曜石炭黑胶囊（`#23282B` + 纯白字 `14.90:1` AAA）**，在一片清透蓝绿中形成无可替代的视觉锚点；交互焦点与激活状态用清澈青蓝（`#00748F` 文字 / `#38CBE4` 图形边线）点亮。

**最适用场景**：初中/高中知识闪卡、英语词卡与听力精练、错题复习、专注计时与习惯打卡、心情手记、轻量化效率工具。

---

## 二、T0–T3 完整语义令牌（已通过 WCAG 2.1 AA/AAA 核验）

可复用样式文件：`assets/themes/mint-breeze.css`（挂载 `data-theme="mint-breeze"` 即生效）。

```css
:root[data-theme="mint-breeze"],
[data-theme="mint-breeze"] {
  /* === T0: 材质原生色板 === */
  --mb-ice-start: #D2F7F9;        /* 冰青画布起点 */
  --mb-mint-mid: #DFFAF2;         /* 薄荷清风中段 */
  --mb-mist-end: #EFFBFC;         /* 浅雾收尾 */
  --mb-calm-bg: #ECF9FB;          /* calm 密集视图霜白冰蓝底布 */
  --mb-white: #FFFFFF;            /* 澄澈雾白主卡面 */
  --mb-ice-tint: #EAF9FB;         /* 次级轻冰青瓦片（KPI 块 / 胶囊槽 / 选中卡底） */
  --mb-hairline: #B8EBF2;         /* 冰青发丝细边 */
  --mb-cyan-edge: #38CBE4;        /* 激活态清透青蓝描边 / 滑块与开关填充 */
  --mb-charcoal: #1F262A;         /* 石墨深炭主墨水（AAA 15.34:1，禁纯黑 #000） */
  --mb-slate-2: #34424A;          /* 次级标题炭灰（10.37:1 AAA） */
  --mb-slate-sub: #4E616B;        /* 辅助注脚石板灰（6.47:1 AA） */
  --mb-mist-line: #94A5B1;        /* 极细分割线 / 未激活图标（禁写小正文） */
  --mb-cyan-ink: #00748F;         /* 交互深青蓝文字与焦点环（5.39:1 AA on white） */
  --mb-obsidian: #23282B;         /* 曜石炭胶囊主钮（纯白字 14.90:1 AAA） */
  --mb-obsidian-hover: #343C40;   /* 悬停微亮 */
  --mb-obsidian-press: #15191B;   /* 压实深炭 */
  --mb-select: #C6F4F7;           /* 冰青荧光扫底（石墨字 12.92:1 AAA） */
  --mb-ok: #137A55;               /* 薄荷森林通过绿（5.33:1 AA） */
  --mb-ok-soft: #E1F8EE;          /* 通过浅薄荷底 */
  --mb-danger: #BE363E;           /* 柔珊瑚红纠错色（5.55:1 AA） */
  --mb-danger-soft: #FDEEEF;      /* 纠错浅红底 */

  /* 六色清爽图表与云朵装饰色（严格隔离装饰层） */
  --mb-bar-1: #4DDDF2;
  --mb-bar-2: #8BEAF4;
  --mb-bar-3: #71E6B2;
  --mb-bar-4: #B6FAD6;
  --mb-bar-5: #D0C7FD;
  --mb-bar-6: #A7B9FC;

  /* 冷青石板有色阴影三元组（禁纯黑） */
  --shade-rgb: 26 92 108;

  /* === T1: 语义角色映射 === */
  --bg: var(--mb-ice-start);
  --bg-calm: var(--mb-calm-bg);
  --surface: var(--mb-white);
  --surface-elevated: #FFFFFF;
  --surface-muted: var(--mb-ice-tint);
  --ink: var(--mb-charcoal);
  --ink-2: var(--mb-slate-2);
  --ink-sub: var(--mb-slate-sub);
  --interactive: var(--mb-cyan-ink);
  --primary: var(--mb-obsidian);
  --primary-hover: var(--mb-obsidian-hover);
  --primary-press: var(--mb-obsidian-press);
  --primary-fg: #FFFFFF;
  --highlight: var(--mb-select);
  --ok: var(--mb-ok);
  --ok-bg: var(--mb-ok-soft);
  --danger: var(--mb-danger);
  --danger-bg: var(--mb-danger-soft);
  --border: var(--mb-hairline);
  --border-strong: var(--mb-cyan-edge);
  --focus: var(--mb-cyan-ink);

  /* === T2: 风格匠心旋钮 === */
  --radius-card: 22px;
  --radius-tile: 16px;
  --radius-control: 14px;
  --radius-pill: 999px;
  --craft-tilt-max: 0deg;         /* 极简清爽风保持绝对端正，不倾斜卡片 */
  --craft-wobble: 0.4;            /* 仅关键数字下划线/圆圈允许轻手绘弧线 */
  --craft-offset: 0px;
  --shadow-k: 1;
  --shadow-hair: 0 1px 2px rgb(var(--shade-rgb) / calc(0.08 * var(--shadow-k)));
  --shadow-slip: 0 2px 6px rgb(var(--shade-rgb) / calc(0.08 * var(--shadow-k))), 0 4px 10px -4px rgb(var(--shade-rgb) / calc(0.10 * var(--shadow-k)));
  --shadow-card: 0 1px 2px rgb(var(--shade-rgb) / calc(0.06 * var(--shadow-k))), 0 10px 24px -12px rgb(var(--shade-rgb) / calc(0.16 * var(--shadow-k)));
  --shadow-lift: 0 4px 10px rgb(var(--shade-rgb) / calc(0.10 * var(--shadow-k))), 0 18px 34px -12px rgb(var(--shade-rgb) / calc(0.20 * var(--shadow-k)));

  /* === T3: 字体栈 === */
  --font-display: "Plus Jakarta Sans", "PingFang SC", "HarmonyOS Sans SC", "Hiragino Sans GB", -apple-system, sans-serif;
  --font-body: "Plus Jakarta Sans", "PingFang SC", "HarmonyOS Sans SC", "Hiragino Sans GB", -apple-system, sans-serif;
  --font-mono: "JetBrains Mono", "SF Mono", ui-monospace, monospace;
}
```

### 自动化 WCAG 2.1 对比度实测账本

| 配对角色 | 前景 / 背景 | 实测对比度 | 标准门禁 | 状态 |
|---|---|---|---|---|
| 主正文 / 澄澈白卡 | `#1F262A` / `#FFFFFF` | **15.34:1** | ≥ 7.0:1 (AAA) | PASS |
| 次级标题 / 澄澈白卡 | `#34424A` / `#FFFFFF` | **10.37:1** | ≥ 5.5:1 (AAA) | PASS |
| 辅助注脚 / 澄澈白卡 | `#4E616B` / `#FFFFFF` | **6.47:1** | ≥ 4.5:1 (AA) | PASS |
| 交互深青 / 澄澈白卡 | `#00748F` / `#FFFFFF` | **5.39:1** | ≥ 4.5:1 (AA) | PASS |
| 主钮纯白 / 曜石炭钮 | `#FFFFFF` / `#23282B` | **14.90:1** | ≥ 4.5:1 (AAA) | PASS |
| 通过薄荷绿 / 白卡 | `#137A55` / `#FFFFFF` | **5.33:1** | ≥ 4.5:1 (AA) | PASS |
| 纠错柔珊瑚 / 白卡 | `#BE363E` / `#FFFFFF` | **5.55:1** | ≥ 4.5:1 (AA) | PASS |
| 主正文 / 冰青荧光底 | `#1F262A` / `#C6F4F7` | **12.92:1** | ≥ 7.0:1 (AAA) | PASS |
| 主正文 / 冰青画布 | `#1F262A` / `#D2F7F9` | **13.45:1** | ≥ 4.5:1 (AAA) | PASS |
| 主正文 / 冰青 KPI 砖 | `#1F262A` / `#EAF9FB` | **14.20:1** | ≥ 7.0:1 (AAA) | PASS |

---

## 三、材质表面体系（4 级承载面）

1. **L0 清风斜向渐变画布**：`linear-gradient(155deg, #D2F7F9 0%, #DFFAF2 55%, #EFFBFC 100%)`，在 `calm` 模式下收平为纯净 `#ECF9FB`，保证长列表如纸般安静。
2. **L1 澄澈雾白卡（`--surface: #FFFFFF`）**：`border: 1px solid #B8EBF2; border-radius: 22px; box-shadow: var(--shadow-card);`，依靠精确留白与细青边框区隔层次。
3. **L2 冰青激活选卡**：选中项或聚焦重点卡切换为 `background: #EAF9FB; border: 1.5px solid #38CBE4;`，轻盈高亮不抢正文。
4. **L3 曜石焦点层**：仅用于全屏唯一 Primary CTA 与深色轻 Toast，制造极简高级反差。

---

## 四、字体与中文混排方案

- **极简几何无衬线（`--font-display` / `--font-body`）**：英文与数字采用 `Plus Jakarta Sans`（绝不使用泛滥的 `Inter`），中文配 `PingFang SC` / `HarmonyOS Sans SC`；字重拉开明显层级（标题 `700`、正文 `400/500`、元信息 `500`）。
- **核心数据表达**：KPI 大数字 `34px–42px`、`font-weight: 700`、`tabular-nums`、`letter-spacing: -0.02em`，搭配一笔清透青蓝（`#38CBE4`）弧形下划线或圆圈手绘点缀，保留极简中的人文温度。

---

## 五、标志性组件与五态结构化配方

| 组件 | 视觉特征与五态结构变化 |
|---|---|
| **Obsidian Capsule Primary CTA** | `height: 52px; border-radius: 999px; background: #23282B; color: #FFF;`；`hover` 轻抬 `-1px` 并微亮至 `#343C40`；`active` `scale(0.985)` 压实至 `#15191B`（零文字漂移）；`focus-visible` 叠加 `3px solid #00748F` 外环 + `2px` 偏移；`disabled` 切 `#EAF9FB` 虚线浅冰底 + `#4E616B` 字。 |
| **Secondary 冰线胶囊钮** | `min-height: 44px; background: #FFFFFF; border: 1.5px solid #B8EBF2; color: #1F262A;`，悬停边框点亮至 `#38CBE4` 并转 `#EAF9FB` 轻底。 |
| **清风滑块与开关（Switch / Slider）** | 激活轨道填充清透冰青 `#38CBE4`，关闭态为 `#DCECEF`，白色圆滑块配轻盈青影；点击热区全包 `≥ 44px`。 |
| **Tabs 极简下划线** | 未激活石板灰 `#4E616B`，激活切石墨黑 `#1F262A` + `2.5px` 亮青 `#38CBE4` 圆角指示条。 |
| **线性图标与微笑云贴纸** | 功能图标采用 **极简等宽单线风（`1.75px` stroke、`#1F262A`、圆头圆角）**；仅在成就、心情打卡或空状态点缀 1–2 枚浅青/薄荷/薰衣草微笑小云朵贴纸。 |

---

## 六、T2 匠心旋钮与 `calm` 降噪规则

在长目录、错题搜索与统计账本页面启用 `data-density="calm"`：
- 渐变背景收敛为单色冰雾白 `#ECF9FB`；
- 隐藏所有微笑云朵贴纸与装饰圆圈，阴影衰减至 `--shadow-k: 0.45`；
- 列表项收紧为干净纯白卡片 + `1px solid #DEF4F7` 细线，最大化文本扫描速度。

---

## 七、专属 6 类语义动效调校

赋予「清风微拂的丝滑阻尼感」（无夸张弹跳）：
1. **Press**：`90ms ease-out` 轻压 `scale(0.985)`；
2. **State Flip**：`160ms cubic-bezier(0.2, 0.8, 0.2, 1)` 丝滑切换，无过冲；
3. **Content Reveal**：`200ms` 淡入 + `6px` 轻位移，外框清风渐变纹丝不动；
4. **Reward Pop**：柔和薄荷绿勾号 `220ms` 描画弹出 + 微光淡散；
5. **Error Shake**：克制微晃 `±3px` + 柔珊瑚红描边；
6. **Reduced Motion**：`--motion: 0` 全部瞬时落终态。

---

## 八、主题专属 House Rules（绝对禁止红线）

1. **严禁纯黑 `#000000` 与 `Inter` 字体**：深色锚点统一用带冷蓝底调的 `#1F262A` / `#23282B`，西文字体用 `Plus Jakarta Sans` 而非 `Inter`。
2. **严禁用高亮度 `#48DDF4` 直接写正文或白字按钮**：`#48DDF4` 在白底上对比度不足 `2:1`，仅限图形边框、开关轨道、进度条与图表柱；任何青色文字必须使用深青 `#00748F`（`5.39:1` AA）。
3. **严禁把卡片倾斜或套厚重卡通描边**：本风格追求极简清透，卡片必须保持 `0deg` 端正，边框维持 `1px–1.5px` 发丝精致度。
4. **严禁使用高饱和暖黄/大红污染蓝绿主调**：除语义纠错柔珊瑚 `#BE363E` 外，保持冷青-薄荷-薰衣草的清凉色域统一。
5. **严禁系统 Emoji 与运行时 SVG 滤镜**：全部功能图标用 `1.75px` 等宽单线 SVG，禁止 `feTurbulence` / `feGaussianBlur`。
