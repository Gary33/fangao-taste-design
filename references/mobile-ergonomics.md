# Mobile-First Ergonomics & Zero-Drift Button Contract (99% 移动端刚性规范)

> 本规范属于 **不可变物理底座（Invariant Layer）**，优先级高于任何风格主题包（`themes/*.md`）。无论切换哪套风格，字号可读性、拇指触控区、安全区避让与按钮内图文对齐必须 **100% 锁定一致**，绝不因换肤破坏前端操作体验。

---

## 一、视口基准与桌面居中容器

1. **第一设计视口**：以 **`375px`（小屏硬底线）** 与 **`390px`（主流手机）** 为唯一基准进行排版，确保所有内容在 `375px` 宽度下零截断、零挤压、零横向溢出（`scrollWidth <= innerWidth`）。
2. **桌面端展示策略（防止移动端页面被横向拉变形）**：
   - 当视口 `>= 768px` 时，页面主体锁定居中在 **`max-width: 440px`**（单列手机学习页）或 **`max-width: 480px`**（带地图/多格控制台）的圆角画幅内，外层由主题背景色/氛围画布托底；
   - 严禁把 99% 移动端产品在桌面端硬改回大侧边栏或多列宽表，确保桌面预览与手机真机 1:1 一致。
3. **安全区与动态视口硬约束**：
   - 全屏容器一律使用 `min-height: 100dvh`，**严禁 `100vh` / `h-screen`**；
   - 顶部栏：`padding-top: calc(12px + env(safe-area-inset-top))`；
   - 底部栏：`padding-bottom: calc(12px + env(safe-area-inset-bottom))`；
   - 根元素：`overflow-x: clip;`（严禁在含 `position: sticky` 的祖先壳层上写 `overflow: hidden`）。

---

## 二、锁定移动端字号阶梯（Type Scale — 跨风格统一物理尺寸）

风格包只允许更改 `font-family`、颜色与字重微调，**严禁突破以下物理字号范围**：

| Token 变量 | 锁定字号 | 字重 | 行高 | 语义用途与防溢出边界 |
|---|---|---|---|---|
| `--t-hero-num` | `36px–46px` | `900` | `1.05` | 核心大数字 / 算式 / 大字母（强制 `font-variant-numeric: tabular-nums`） |
| `--t-display` | `24px–26px` | `800–900` | `1.28` | 页面主标题 / 闪卡核心题干（题干上限 `26px`，防止长题折成 5 行挤出首屏） |
| `--t-h2` | `17px–19px` | `800` | `1.35` | 分区标题 / 答案题干 / 弹窗标题 |
| `--t-btn-lg` | `16px–17px` | `750–850` | **`1`** | 主行动按钮（Primary CTA）文字 |
| `--t-body` | **`15px–16px`** | `500–600` | `1.55–1.6` | 正文 / 解析要点（**绝对底线 `14px`**，禁止更小正文） |
| `--t-btn-sm` | `14px–15px` | `700–800` | **`1`** | 次级按钮 / 胶囊筛选 / 列表操作 |
| `--t-meta` | `12px–13px` | `650–750` | `1.25` | 胶囊角标 / 进度数字 / 底栏文字（**绝对底线 `11.5px`**） |

---

## 三、拇指触控与间距铁律（Touch Ergonomics）

| 控件类别 | 锁定物理尺寸 | 间距 / 位置约束 |
|---|---|---|
| **主行动按钮（Primary CTA）** | 高度锁定 **`52px`**（全宽或 `min-width: 184px`） | 置于下半屏拇指黄金区，同屏主按钮 `≤ 1` 个 |
| **次级按钮 / 筛选胶囊 / 音频键** | 高度 **`≥ 44px`**，左右内边距 `≥ 16px` | 相邻可点控件间距 **`≥ 10px`**（防止大拇指误触） |
| **顶栏图标按钮（返回 / 关闭 / 音效）** | 严格 **`44px × 44px`** 正圆或方圆 | 顶栏总高固定 `56px`（不含 safe-area） |
| **滑块 / 范围输入控件** | 可视轨道 `18–22px`，**隐形触控热区必须 `≥ 44px` 高** | 确保手指能一次拖中 |
| **答题选项格（2×2 卡片）** | 高度锁定 **`64px–68px`** | `gap: 10px–12px` |
| **数字键盘 / 紧凑配对项** | 高度锁定 **`52px–56px`** | `gap: 10px` |
| **底部固定导航栏** | 固定内容高 **`62px`**（+ safe-area-bottom） | **所有含底栏的页面滚动区强制 `padding-bottom: calc(96px + env(safe-area-inset-bottom))`**，彻底杜绝滚到底时最后一张卡或按钮被底栏遮挡！ |

---

## 四、零漂移按钮 CSS 铁律（Zero-Drift Button Contract）

针对中文界面中最常见的「文字偏上/偏下、图标撑大把字挤成竖排、垂直图标字高参差、3D 按压引发整页抖动」四大漂移问题，**所有可点击按钮必须遵守以下 6 条 CSS 原语**：

1. **定高不靠上下 padding 撑**：用 `height` / `min-height` 锁定高度，垂直 `padding` 设为 `0`（仅写水平 `padding: 0 20px`）。
2. **强制 `line-height: 1` + Flex 绝对居中**：消除中文 `line-height: 1.6` 导致的基线偏置。
3. **按钮内图标强制锁死宽高与不缩放**：全局预设 `button svg { width: 18px; height: 18px; flex: 0 0 auto; display: block; pointer-events: none; }`，具体组件按需覆写精确像素，**绝不允许出现无尺寸限制的裸 `<svg>` 或 `<img>`**。
4. **单行防折行**：所有单行按钮、胶囊、链接文字强制 `white-space: nowrap;`，若文本动态超长则在内部 `<span>` 上做 `overflow: hidden; text-overflow: ellipsis;`。
5. **垂直图文按钮（底栏 Tab / 3 档评分卡 / 模式标签）强制 Grid 固定槽位**：
   用 `grid-template-rows: <图标固定高度> auto` 钉死图标槽位高度，确保同一排所有按钮的文字严格落在同一条水平基线上，绝不因某个图标高 2px 就整体上下漂移！
6. **按压态禁止改盒模型**：`:active` 与 `:hover` **只允许变更 `transform` 和 `box-shadow`**，严禁修改 `border-bottom-width`、`padding`、`height` 或 `margin`！

### 标准零漂移 CSS 基准代码（所有项目直接复用）

```css
/* 1. 横向单行按钮零漂移底座 */
.btn-base {
  box-sizing: border-box;
  position: relative;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  min-height: 44px;
  padding: 0 20px;
  line-height: 1;
  white-space: nowrap;
  flex-shrink: 0;
  user-select: none;
  -webkit-tap-highlight-color: transparent;
  touch-action: manipulation;
}
.btn-base.btn-primary {
  min-height: 52px;
  padding: 0 24px;
  font-size: 16.5px;
  font-weight: 800;
}
.btn-base > svg,
.btn-base > img,
.btn-base > .btn-icon {
  width: 18px;
  height: 18px;
  flex: 0 0 auto;
  display: block;
  object-fit: contain;
  pointer-events: none;
}

/* 2. 垂直图文按钮（底栏 / 评分卡 / 模式格）零漂移定槽底座 */
.btn-stack {
  box-sizing: border-box;
  position: relative;
  display: grid;
  grid-template-rows: 32px auto; /* 图标槽严格定高，文字基线绝对齐平 */
  justify-items: center;
  align-items: center;
  align-content: center;
  row-gap: 4px;
  min-height: 54px;
  padding: 6px 4px;
  line-height: 1;
  white-space: nowrap;
  user-select: none;
}
.btn-stack > .slot-icon {
  width: 32px;
  height: 32px;
  display: grid;
  place-items: center;
}
.btn-stack > .slot-icon > svg,
.btn-stack > .slot-icon > img {
  width: 28px;
  height: 28px;
  object-fit: contain;
  display: block;
}

/* 3. 纯 GPU 触感按压（绝不改动 border/padding/height） */
.btn-tactile:not(:disabled) {
  transition: transform .16s cubic-bezier(.34, 1.48, .64, 1), box-shadow .16s ease, background-color .16s ease;
}
.btn-tactile:not(:disabled):active {
  transform: translateY(2px) scale(.98);
}
```
