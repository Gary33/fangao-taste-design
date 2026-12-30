# Theme Preset #3: `storybook-meadow`（缤纷多彩 · 水彩绘本花园）

> **设计定位**：晴空水彩绘本般的童趣自然世界。以通透天蓝水彩底布托起奶油纸卡，标志性的 **天蓝双框手绘卡边 + 光泽草绿糖果胶囊按钮 + 柔和六色水彩数据条**，兼具童话故事感与清晰阅读结构，原生融合 `fangao-taste-design` 的 **99% 移动端人体工学锁死、零按钮漂移与零闪烁局部渲染底座**。

---

## 一、核心世界观（一条隐喻统领全站）

**「阳光草地上摊开的彩色水彩自然观察绘本」**
- **画布（Backdrop）**：明快天空蓝（`#67D0FC` 配柔和云天渐变）构成沉浸绘本舞台，与奶油米纸卡面形成高达 `1.63:1` 的自然明暗分离；密集账本/目录视图切入轻盈冰空蓝（`#EBF7FF`）。
- **承载面（Surfaces）**：温暖水彩画纸奶油面（`#FDF6E7`），外缘套标志性 **天蓝双框描边**（外圈 `#7FC8EC` + 内嵌 `#FFFDF7` 细白光边），仿佛手工装裱的插画页。
- **操作层次（Action Hierarchy）**：胡桃深棕墨水（`#4B3429`）负责一切文字；全屏唯一主行动按钮采用 **高光泽草绿立体糖果胶囊**（深翠渐变 + 顶部柔和反光高光线 + 底部 `3px` 立体按压唇边）；链接与激活页签用明澈钴蓝（`#1C5AC4`）。

**最适用场景**：自然科普观察课、少儿百科与故事阅读、低龄语文古诗绘本、儿童互动闯关与习惯养成花园。

---

## 二、T0–T3 完整语义令牌（已通过 WCAG 2.1 AA/AAA 核验）

可复用样式文件：`assets/themes/storybook-meadow.css`（挂载 `data-theme="storybook-meadow"` 即生效）。

```css
:root[data-theme="storybook-meadow"],
[data-theme="storybook-meadow"] {
  /* === T0: 材质原生色板 === */
  --sm-sky: #67D0FC;              /* 晴空水彩主画布 */
  --sm-sky-soft: #9CE1FE;         /* 晴空柔和顶光 */
  --sm-sky-calm: #EBF7FF;         /* calm 密集视图淡天蓝底布 */
  --sm-paper: #FDF6E7;            /* 暖水彩奶油主纸面 */
  --sm-paper-warm: #F6EBCE;       /* 暖杏次级纸面（KPI 瓦片 / 提示底块） */
  --sm-frame-sky: #7FC8EC;        /* 标志性天蓝手绘双框外边 */
  --sm-frame-gold: #EAC86B;       /* 强调/精选卡片暖金边 */
  --sm-walnut: #4B3429;           /* 胡桃深棕主墨水（AAA 10.71:1 on paper） */
  --sm-walnut-2: #6B5044;         /* 暖棕次级标题/线条（6.83:1） */
  --sm-walnut-sub: #725649;       /* 辅助说明文字（6.21:1 AA） */
  --sm-taupe-line: #C7B2A5;       /* 细分割线 / 禁用边框（禁写正文） */
  --sm-cobalt: #1C5AC4;           /* 交互钴蓝：Tab 下划线、链接、焦点环（5.90:1 AA） */
  --sm-meadow-top: #45A124;       /* 草绿主钮顶部高亮色 */
  --sm-meadow-cta: #2E7D17;       /* 草绿主钮稳态色（纯白字 5.17:1 AA） */
  --sm-meadow-lip: #1F5B0E;       /* 草绿主钮底部立体按压唇边 */
  --sm-butter: #FDEA85;           /* 奶油黄高亮扫底（胡桃字 9.48:1 AAA） */
  --sm-ok: #1B7D46;               /* 森林绿通过色（4.80:1 AA） */
  --sm-ok-soft: #E4F7EB;          /* 通过浅绿底 */
  --sm-danger: #C5322D;           /* 浆果红纠错色（5.04:1 AA） */
  --sm-danger-soft: #FDECEB;      /* 纠错浅红底 */

  /* 六色水彩装饰色板（仅用于柱状图、观察贴纸、步骤徽章，严禁用于正文） */
  --sm-wc-pink: #FB7EAE;
  --sm-wc-yellow: #FCD720;
  --sm-wc-lime: #96D642;
  --sm-wc-sky: #5EC0FC;
  --sm-wc-lavender: #B1A6F0;
  --sm-wc-peach: #FB9C61;

  /* 晴空水彩有色阴影三元组（海蓝灰调，绝不用纯黑） */
  --shade-rgb: 42 102 140;

  /* === T1: 语义角色映射 === */
  --bg: var(--sm-sky);
  --bg-calm: var(--sm-sky-calm);
  --surface: var(--sm-paper);
  --surface-elevated: #FFFDF7;
  --surface-muted: var(--sm-paper-warm);
  --ink: var(--sm-walnut);
  --ink-2: var(--sm-walnut-2);
  --ink-sub: var(--sm-walnut-sub);
  --interactive: var(--sm-cobalt);
  --primary: var(--sm-meadow-cta);
  --primary-hover: #368E1C;
  --primary-press: #236410;
  --primary-fg: #FFFFFF;
  --highlight: var(--sm-butter);
  --ok: var(--sm-ok);
  --ok-bg: var(--sm-ok-soft);
  --danger: var(--sm-danger);
  --danger-bg: var(--sm-danger-soft);
  --border: var(--sm-frame-sky);
  --border-strong: #56B2E0;
  --focus: var(--sm-cobalt);

  /* === T2: 风格匠心旋钮 === */
  --radius-card: 20px;
  --radius-tile: 14px;
  --radius-control: 14px;
  --radius-pill: 999px;
  --craft-tilt-max: 1.2deg;
  --craft-wobble: 1;
  --craft-offset: 2px;
  --shadow-k: 1;
  --shadow-hair: 0 1px 2px rgb(var(--shade-rgb) / calc(0.14 * var(--shadow-k)));
  --shadow-slip: 0 2px 4px rgb(var(--shade-rgb) / calc(0.16 * var(--shadow-k))), 0 4px 10px -4px rgb(var(--shade-rgb) / calc(0.20 * var(--shadow-k)));
  --shadow-card: inset 0 0 0 2.5px #FFFDF7, 0 2px 4px rgb(var(--shade-rgb) / calc(0.16 * var(--shadow-k))), 0 10px 20px -10px rgb(var(--shade-rgb) / calc(0.28 * var(--shadow-k)));
  --shadow-lift: inset 0 0 0 2.5px #FFFDF7, 0 4px 10px rgb(var(--shade-rgb) / calc(0.20 * var(--shadow-k))), 0 16px 28px -10px rgb(var(--shade-rgb) / calc(0.32 * var(--shadow-k)));

  /* === T3: 字体栈 === */
  --font-display: "Baloo 2", "Fredoka", "PingFang SC", "Hiragino Sans GB", "YouYuan", rounded, sans-serif;
  --font-body: "Nunito", "PingFang SC", "HarmonyOS Sans SC", "Hiragino Sans GB", -apple-system, sans-serif;
  --font-mono: "Baloo 2", ui-rounded, ui-monospace, monospace;
}
```

### 自动化 WCAG 2.1 对比度实测账本

| 配对角色 | 前景 / 背景 | 实测对比度 | 标准门禁 | 状态 |
|---|---|---|---|---|
| 主正文 / 水彩奶油纸 | `#4B3429` / `#FDF6E7` | **10.71:1** | ≥ 7.0:1 (AAA) | PASS |
| 次级标题 / 水彩奶油纸 | `#6B5044` / `#FDF6E7` | **6.83:1** | ≥ 5.5:1 (AA+) | PASS |
| 辅助注脚 / 水彩奶油纸 | `#725649` / `#FDF6E7` | **6.21:1** | ≥ 4.5:1 (AA) | PASS |
| 交互钴蓝 / 水彩奶油纸 | `#1C5AC4` / `#FDF6E7` | **5.90:1** | ≥ 4.5:1 (AA) | PASS |
| 主钮纯白 / 光泽草绿 | `#FFFFFF` / `#2E7D17` | **5.17:1** | ≥ 4.5:1 (AA) | PASS |
| 通过森林绿 / 奶油纸 | `#1B7D46` / `#FDF6E7` | **4.80:1** | ≥ 4.5:1 (AA) | PASS |
| 纠错浆果红 / 奶油纸 | `#C5322D` / `#FDF6E7` | **5.04:1** | ≥ 4.5:1 (AA) | PASS |
| 主正文 / 奶油黄扫底 | `#4B3429` / `#FDEA85` | **9.48:1** | ≥ 7.0:1 (AAA) | PASS |
| 主正文 / 晴空蓝画布 | `#4B3429` / `#67D0FC` | **6.59:1** | ≥ 4.5:1 (AA) | PASS |
| 奶油卡面 / 晴空画布 | `#FDF6E7` / `#67D0FC` | **1.63:1** | ≥ 1.6:1 | PASS |

---

## 三、材质表面体系（4 级承载面）

1. **L0 晴空水彩画布（`--bg`）**：`linear-gradient(180deg, #7CD8FD 0%, #67D0FC 62%, #8CE0FD 100%)` 配轻柔云弧径向光斑（纯 CSS 渐变，零 SVG 滤镜）；密集页切换为淡天蓝 `#EBF7FF`。
2. **L1 天蓝双框绘本卡（`--surface: #FDF6E7`）**：核心视觉签名为 **`border: 2px solid #7FC8EC; box-shadow: inset 0 0 0 2.5px #FFFDF7, ...`**，外圈天蓝 + 内圈高光白边，让普通卡片瞬间拥有实体插画页的精致装裱感。
3. **L2 暖金高光强调卡**：用于奖励/提示/今日观察重点，将外边切为 `2px solid #EAC86B` + `#FFFDF4` 内白边，搭配柔和淡黄底。
4. **L3 暖杏次级瓦片（`--surface-muted: #F6EBCE`）**：用于 3 格学习记录 KPI 与步骤条背景，避免多重嵌套阴影。

---

## 四、字体与中文混排方案

- **标题与步骤数字（`--font-display`）**：柔和圆润的故事书标题字重（`700–800`），卡片主标题 `20px–22px`、胡桃深棕 `#4B3429`；KPI 大数字 `34px–40px`、`tabular-nums`，关键指标配水彩黄荧光条或珊瑚红手绘圆圈点缀。
- **正文与目录（`--font-body`）**：中文 `14.5px–16px`、行高 `1.6`，保留充足呼吸留白，绝不拥挤堆砌。

---

## 五、标志性组件与五态结构化配方

| 组件 | 视觉特征与五态结构变化 |
|---|---|
| **Glossy Meadow Primary CTA** | `height: 52px; border-radius: 999px; background: linear-gradient(180deg, #45A124 0%, #2E7D17 100%); border: 1.5px solid #246810; box-shadow: inset 0 2px 0 rgba(255,255,255,0.36), 0 3px 0 #1F5B0E, 0 8px 14px -6px rgba(31,91,14,0.35);`；`hover` 轻提亮度；`active` `translateY(2px)` 且底部唇边收短至 `0 1px 0 #1F5B0E`；`focus-visible` 外加 `3px solid #1C5AC4` 焦点环；`disabled` 切虚线 `#C7B2A5` + `#F6EBCE` 暖杏灰底。 |
| **Secondary 奶油纸胶囊钮** | `min-height: 44px; background: #FFFDF7; border: 2px solid #7FC8EC; color: #4B3429;`，悬停边线加深至 `#1C5AC4`。 |
| **绘本下划线 Tabs（如 `观察 / 练习`）** | 顶栏柔和文字页签，激活项文字转 `#1C5AC4` 钴蓝加粗并配 `3px` 圆头水彩蓝底条（`border-radius: 99px`），丝滑平移切换。 |
| **圆形步骤指示器（`1 — 2 — 3`）** | `28px` 暖棕/天蓝双边圆徽，已完成切草绿底白勾，当前步切奶油黄高亮，连接线用暖灰虚线或实线。 |
| **六色水彩统计柱条** | 采用 `wc-pink / wc-yellow / wc-lime / wc-sky / wc-lavender / wc-peach` 柔和渐变圆顶柱（`border-radius: 10px 10px 4px 4px`），柱顶标胡桃深棕清晰数值，不喧宾夺主。 |
| **插画图标规范** | 采用温暖水彩彩铅风双色/多色圆润图标（深胡桃描边 `1.8px` + 柔和亮粉/天蓝/草绿填色），保持温和故事感，禁止扁平冰冷线框图标混搭。 |

---

## 六、T2 匠心旋钮与 `calm` 降噪规则

在课程目录、错题本、完整学习记录页面启用 `data-density="calm"`：
- 天蓝画布切换至淡雅 `#EBF7FF`，移除云朵波浪外装饰，仅保留干净单线天蓝外框（`1.5px solid #B5E0F5`）；
- `--craft-tilt-max: 0deg; --shadow-k: 0.5;`，卡片保持端正纯奶油纸面 `#FDF9EE`，聚焦目录文字、页码与右侧轻状态圆点。

---

## 七、专属 6 类语义动效调校

赋予「水彩糖果轻盈弹落感」：
1. **Press**：草绿糖果按钮底部 `3px` 唇边压缩归位（`90ms`），高光保持稳定零漂移；
2. **State Flip**：下划线 Tab 与步骤圆徽 `180ms` 平滑滑动与填充；
3. **Content Reveal**：卡片局部换题 `240ms` 轻上浮渐入，外框天蓝双边与顶栏永不重绘；
4. **Reward Pop**：水彩星星与绿叶徽章 `260ms` 缩放弹起 + 柔彩水彩圆点飘落；
5. **Error Shake**：轻柔左右摇晃 `280ms` + 浆果红双框描边；
6. **Reduced Motion**：`--motion: 0` 立即归零时长。

---

## 八、主题专属 House Rules（绝对禁止红线）

1. **严禁纯黑与冷硬灰**：禁止 `#000000` 及冷黑阴影，一切文字墨水使用胡桃棕 `#4B3429`–`#725649`，阴影使用晴空海蓝灰 `42 102 140`。
2. **严禁用浅荧光绿直接垫白字**：原图高光浅绿（`#69C832`）垫白字对比度不足 3:1，按钮主色段必须压实至 `#2E7D17`（整体渐变 `#45A124 → #2E7D17` 确保白字区 `≥ 4.8:1` AA）。
3. **严禁破坏天蓝双框卡片签名**：主卡片不能退化为普通白底灰线框，必须保留奶油纸面 `#FDF6E7` + 天蓝框 `#7FC8EC` 的绘本辨识度。
4. **严禁云朵波浪边框套在密集长列表上**：云朵装饰仅限聚焦弹窗/单卡，长列表必须走 `data-density="calm"` 干净双线卡片。
5. **严禁系统 Emoji 与运行时 SVG 滤镜**：全部图形由矢量/预渲染图构成，禁止 `feTurbulence` / `feGaussianBlur`。
