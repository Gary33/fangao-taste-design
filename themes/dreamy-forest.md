# Theme Preset #5: `dreamy-forest`（梦幻森林 · 奶油糖果绘本森林）

> **设计定位**：棉花糖奶油与马卡龙果冻交织的童话绘本森林。以柔粉奶油底布承托珍珠白双边霜糖卡片，标志性的 **草莓玫瑰光泽胶囊主钮 + 五色马卡龙双边圆角方砖 + 星星成长徽章与木牌进度条**，自带高亲和陪伴感，原生融合 `fangao-taste-design` 的 **99% 移动端人体工学锁死、零按钮漂移与零闪烁局部渲染底座**。

---

## 一、核心世界观（一条隐喻统领全站）

**「童话森林里点亮柔光的奶油马卡龙绘本小屋」**
- **画布（Backdrop）**：温和樱花奶霜粉（`#FCEEF2` 配柔暖桃白渐变），让视觉瞬间放松；密集列表/数据页切入极淡奶白粉（`#FDF6F8`）。
- **承载面（Surfaces）**：珍珠奶白卡（`#FFFDFB`）外嵌标志性 **奶霜双层糖霜边框**（`border: 2px solid #F3D1DC` + 内圈 `#FFFFFF` 柔白高光边），卡片像一块温润的奶油小饼干。
- **色彩语法（Macaron Frosting）**：焦糖可可棕墨水（`#5C342B`）保证高对比易读；唯一主行动按钮采用 **草莓玫瑰光泽胶囊**（粉玫光泽渐变 + 顶部柔白反光条，深段压实至 `#CC3E68` 确保白字 `4.71:1` AA）；五大功能区瓷砖采用草莓/晴空/蜂蜜/薄荷/香芋五色马卡龙浅霜色，严格限定在卡片底色与勋章装饰层。

**最适用场景**：绘本馆/听故事微应用、少儿儿歌与互动陪伴、成长任务与星星积分激励、低龄儿童综合启蒙首页与乐园面板。

---

## 二、T0–T3 完整语义令牌（已通过 WCAG 2.1 AA/AAA 核验）

可复用样式文件：`assets/themes/dreamy-forest.css`（挂载 `data-theme="dreamy-forest"` 即生效）。

```css
:root[data-theme="dreamy-forest"],
[data-theme="dreamy-forest"] {
  /* === T0: 材质原生色板 === */
  --df-blush: #FCEEF2;            /* 樱花奶霜主画布 */
  --df-blush-calm: #FDF6F8;       /* calm 密集视图极淡粉奶底布 */
  --df-pearl: #FFFDFB;            /* 珍珠奶白主卡面 */
  --df-frost-pink: #FDE7EE;       /* 草莓浅霜次级面 */
  --df-rim-rose: #F3D1DC;         /* 标志性玫瑰奶霜双框外边 */
  --df-rim-cream: #F2DEC9;        /* 奶油蜂蜜卡边 */
  --df-caramel: #5C342B;          /* 焦糖可可主墨水（AAA 10.45:1 on pearl） */
  --df-caramel-2: #76463C;        /* 暖可可次级标题（7.63:1 AAA） */
  --df-caramel-sub: #815247;      /* 辅助说明文字（6.40:1 AA） */
  --df-cocoa-line: #D4B5AC;       /* 细分割线 / 禁用边框（禁写正文） */
  --df-sky-ink: #2962BD;          /* 交互晴空蓝：链接、焦点环、激活态（5.79:1 AA） */
  --df-berry-top: #E86A8E;        /* 草莓玫瑰主钮上部高光粉 */
  --df-berry-cta: #CC3E68;        /* 草莓玫瑰主钮主色（纯白字 4.71:1 AA） */
  --df-berry-lip: #A62B50;        /* 草莓玫瑰底部立体唇边 */
  --df-select: #FDE3EC;           /* 草莓奶霜扫底（焦糖字 8.77:1 AAA） */
  --df-ok: #257942;               /* 森林叶绿通过色（5.32:1 AA） */
  --df-ok-soft: #E9F5EB;          /* 薄荷叶浅底 */
  --df-danger: #BE334A;           /* 覆盆子红纠错色（5.50:1 AA） */
  --df-danger-soft: #FDEAEF;      /* 纠错浅粉底 */

  /* 五色马卡龙霜糖瓷砖色板（仅限功能瓷砖、星星徽章、装饰插画） */
  --df-mac-rose: #FDE3EC;   --df-mac-rose-rim: #F6BDD0;
  --df-mac-sky: #E2EFFC;    --df-mac-sky-rim: #B5D7F8;
  --df-mac-honey: #FFEEE3;  --df-mac-honey-rim: #F7D0B5;
  --df-mac-mint: #E9F5EB;   --df-mac-mint-rim: #BBE2C4;
  --df-mac-lilac: #F3E4F7;  --df-mac-lilac-rim: #DEC0EA;

  /* 玫瑰奶棕有色阴影三元组（禁纯黑/冷灰） */
  --shade-rgb: 162 88 104;

  /* === T1: 语义角色映射 === */
  --bg: var(--df-blush);
  --bg-calm: var(--df-blush-calm);
  --surface: var(--df-pearl);
  --surface-elevated: #FFFFFF;
  --surface-muted: var(--df-frost-pink);
  --ink: var(--df-caramel);
  --ink-2: var(--df-caramel-2);
  --ink-sub: var(--df-caramel-sub);
  --interactive: var(--df-sky-ink);
  --primary: var(--df-berry-cta);
  --primary-hover: #D84A74;
  --primary-press: #B03056;
  --primary-fg: #FFFFFF;
  --highlight: var(--df-select);
  --ok: var(--df-ok);
  --ok-bg: var(--df-ok-soft);
  --danger: var(--df-danger);
  --danger-bg: var(--df-danger-soft);
  --border: var(--df-rim-rose);
  --border-strong: #E4A8BC;
  --focus: var(--df-sky-ink);

  /* === T2: 风格匠心旋钮 === */
  --radius-card: 24px;
  --radius-tile: 18px;
  --radius-control: 16px;
  --radius-pill: 999px;
  --craft-tilt-max: 1deg;
  --craft-wobble: 0.6;
  --craft-offset: 2px;
  --shadow-k: 1;
  --shadow-hair: 0 1px 2px rgb(var(--shade-rgb) / calc(0.12 * var(--shadow-k)));
  --shadow-slip: inset 0 1.5px 0 rgba(255,255,255,0.9), 0 2px 6px rgb(var(--shade-rgb) / calc(0.14 * var(--shadow-k)));
  --shadow-card: inset 0 0 0 2px #FFFFFF, 0 2px 4px rgb(var(--shade-rgb) / calc(0.10 * var(--shadow-k))), 0 10px 22px -10px rgb(var(--shade-rgb) / calc(0.22 * var(--shadow-k)));
  --shadow-lift: inset 0 0 0 2px #FFFFFF, 0 4px 10px rgb(var(--shade-rgb) / calc(0.14 * var(--shadow-k))), 0 16px 30px -10px rgb(var(--shade-rgb) / calc(0.26 * var(--shadow-k)));

  /* === T3: 字体栈 === */
  --font-display: "Fredoka", "Nunito", "PingFang SC", "Hiragino Sans GB", "YouYuan", rounded, sans-serif;
  --font-body: "Nunito", "PingFang SC", "HarmonyOS Sans SC", "Hiragino Sans GB", -apple-system, sans-serif;
  --font-mono: "Fredoka", ui-rounded, ui-monospace, monospace;
}
```

### 自动化 WCAG 2.1 对比度实测账本

| 配对角色 | 前景 / 背景 | 实测对比度 | 标准门禁 | 状态 |
|---|---|---|---|---|
| 主正文 / 珍珠奶白卡 | `#5C342B` / `#FFFDFB` | **10.45:1** | ≥ 7.0:1 (AAA) | PASS |
| 次级标题 / 珍珠奶白卡 | `#76463C` / `#FFFDFB` | **7.63:1** | ≥ 5.5:1 (AAA) | PASS |
| 辅助注脚 / 珍珠奶白卡 | `#815247` / `#FFFDFB` | **6.40:1** | ≥ 4.5:1 (AA) | PASS |
| 交互晴空蓝 / 珍珠奶白 | `#2962BD` / `#FFFDFB` | **5.79:1** | ≥ 4.5:1 (AA) | PASS |
| 主钮纯白 / 草莓玫瑰钮 | `#FFFFFF` / `#CC3E68` | **4.71:1** | ≥ 4.5:1 (AA) | PASS |
| 通过森林绿 / 珍珠奶白 | `#257942` / `#FFFDFB` | **5.32:1** | ≥ 4.5:1 (AA) | PASS |
| 纠错覆盆子 / 珍珠奶白 | `#BE334A` / `#FFFDFB` | **5.50:1** | ≥ 4.5:1 (AA) | PASS |
| 主正文 / 草莓霜糖底 | `#5C342B` / `#FDE3EC` | **8.77:1** | ≥ 7.0:1 (AAA) | PASS |
| 主正文 / 樱花奶霜画布 | `#5C342B` / `#FCEEF2` | **9.41:1** | ≥ 4.5:1 (AAA) | PASS |
| 主正文 / 草莓浅霜砖 | `#5C342B` / `#FDE7EE` | **9.01:1** | ≥ 7.0:1 (AAA) | PASS |

---

## 三、材质表面体系（4 级承载面）

1. **L0 樱花奶霜画布（`--bg`）**：`linear-gradient(180deg, #FDF2F5 0%, #FCEEF2 60%, #FFF6EF 100%)`，温和亲肤；密集页切换为更素雅的 `#FDF6F8`。
2. **L1 珍珠奶白双霜边卡（`--surface: #FFFDFB`）**：标志性的 **`border: 2px solid #F3D1DC; box-shadow: inset 0 0 0 2px #FFFFFF, ...`**，外柔粉内亮白，自带棉花糖质感。
3. **L2 五色马卡龙功能瓷砖**：用于首页 2×2 入口卡片（如 `绘本馆` 草莓、`学习乐园` 晴空、`成长任务` 蜂蜜、`儿歌童谣` 薄荷）与 KPI 胶囊，每块瓷砖自带同色系浅霜底 + 稍深粉彩双边 + 顶部 `1.5px` 白色高光。
4. **L3 奶油胶囊顶栏状态条**：用户头像、星星总数（`1250 星星`）采用奶油白双边胶囊挂件，清晰锚定成长激励。

---

## 四、字体与中文混排方案

- **童话圆润标题（`--font-display`）**：圆润饱满字形，主标题 `20px–22px`、`font-weight: 700`、焦糖可可 `#5C342B`；星星积分与成长 KPI 大数字 `32px–38px`、`font-weight: 800`、`tabular-nums`。
- **正文与引导（`--font-body`）**：中文 `14.5px–16px`、行高 `1.6`，输入框占位字简洁有童趣（如 `搜一搜绘本名称`），绝不写防御性长句。

---

## 五、标志性组件与五态结构化配方

| 组件 | 视觉特征与五态结构变化 |
|---|---|
| **Strawberry Gloss Primary CTA** | `height: 52px; border-radius: 999px; background: linear-gradient(180deg, #E25E84 0%, #CC3E68 100%); border: 2px solid #F8C4D4; box-shadow: inset 0 2px 0 rgba(255,255,255,0.42), 0 3px 0 #A62B50, 0 10px 18px -8px rgba(166,43,80,0.38);`；`hover` 提亮粉泽；`active` `translateY(2px)` 底部唇边压至 `1px`；`focus-visible` 叠加 `3px solid #2962BD` 晴空蓝外环；`disabled` 切虚线 `#D4B5AC` + `#FDF6F8` 淡霜底。 |
| **Secondary 奶油糖霜胶囊钮** | `min-height: 44px; background: #FFFDFB; border: 2px solid #F3D1DC; color: #5C342B; box-shadow: var(--shadow-slip);`，悬停边线转 `#CC3E68`。 |
| **马卡龙双边圆角瓷砖（Squircle Tiles）** | `border-radius: 18px`，使用五色马卡龙浅霜底 + 对应色系 `1.5px` 外边 + 内白霜光，内部左图右文或上图下文用 Grid 定槽零漂移。 |
| **成长进度条（Forest Meter）** | 圆角木纹奶油底槽（`#F7E8DB`）+ 草莓粉到蜜桃金渐变进度填充 + 右侧清晰 `860/1000` 焦糖数字标签。 |
| **五色星星徽章 & 童话角色** | 成就角标采用饱满五角星双边圆章；专属森林小动物（小狐狸、小鹿、小兔、猫头鹰、小熊）按需用 AI 生图去底压 WebP，功能图标采用双色圆润奶油矢量 SVG。 |

---

## 六、T2 匠心旋钮与 `calm` 降噪规则

在绘本长目录、成长历史明细、词表检索等密集视图启用 `data-density="calm"`：
- 取消大面积外发光与五色马卡龙同时并排，统一收束为珍珠奶白卡面 `#FFFDFB` + `1px solid #F2DFE4` 素雅细边；
- `--craft-tilt-max: 0deg; --shadow-k: 0.45;`，保留温暖焦糖棕高对比文字与右侧轻量状态徽标。

---

## 七、专属 6 类语义动效调校

赋予「棉花糖柔软果冻弹感」：
1. **Press**：草莓主钮 `90ms` 果冻压实（`translateY(2px)` + 唇边压缩）；
2. **State Flip**：马卡龙 Tab 与瓷砖选中 `200ms cubic-bezier(0.22, 1.15, 0.36, 1)` 轻弹切换；
3. **Content Reveal**：局部卡片内容 `240ms` 轻盈淡入，顶部星星胶囊与底部导航永不闪烁重绘；
4. **Reward Pop**：星星成长徽章 `280ms` 绽放弹出 + 柔和粉金星屑飘散；
5. **Error Shake**：温柔水平微晃 `±3.5px` + 覆盆子红双边提示；
6. **Reduced Motion**：`--motion: 0` 立即归零时长。

---

## 八、主题专属 House Rules（绝对禁止红线）

1. **严禁纯黑与冰冷科技灰**：禁止 `#000000`、`#333333` 及冷黑阴影；正文与图标深色必须采用焦糖可可 `#5C342B`–`#815247`，阴影基色为玫瑰奶棕 `162 88 104`。
2. **严禁用未校准嫩粉 `#FF9BB3` 直接垫白字按钮**：原图高亮嫩粉垫白字不足 `2.3:1`，主按钮实色段必须压实至 `#CC3E68`（`4.71:1` AA），嫩粉仅用于按钮顶部高光饰边、马卡龙底色与装饰贴纸。
3. **严禁在同一屏塞满 5 种马卡龙高饱和色块导致花哨**：单屏最多同时展示 2×2（4 块）浅霜色瓷砖，且主内容阅读区必须保持珍珠奶白 `#FFFDFB`。
4. **严禁大面积强发光模糊阴影**：阴影保持短距离柔和玫瑰奶影，避免黏糊发脏。
5. **严禁系统 Emoji 与运行时 SVG 滤镜**：全部图标与角色采用矢量 SVG 或预生成透明 WebP，禁止 `feTurbulence` / `feGaussianBlur`。
