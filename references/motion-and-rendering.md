# Partial DOM Patching & 6-Type Semantic Motion Library（零闪烁局部更新与语义微动效库）

> 解决 AI 生成交互式前端最常见的两大体验硬伤：
> 1. **页内微交互触发“整页全局闪烁”**（点 `+`/`-`、点音效、点筛选、翻闪卡时无差别 `app.innerHTML = ...` 重建整页，导致整屏重播进场动画、图片闪烁、输入框失焦、滚动跳回顶部）；
> 2. **全站动效呆板单一**（所有交互都只会用同一个 `opacity + translateY(8px)` 淡入）。

---

## 一、渲染分层铁律（No Full-Page Flicker Architecture）

### 铁律 1：严格区分「视图路由切换」与「页内局部更新」

| 操作性质 | 典型行为 | 允许的 DOM 操作 | 绝对禁止 |
|---|---|---|---|
| **一级/二级路由切换** | 切换底栏 Tab（首页 ↔ 章节 ↔ 档案）、进入子页（地图 → 答题页）、返回上一页 | 切换顶层 View 容器，并播放**方向性转场动画**（右进左出 / 左进右出 / 轻柔交叠） | — |
| **页内微状态变更** | 点 `+`/`-` 调数字、拖滑块、切换音效开关、切换模式标签、选筛选胶囊、选配对左列、闪卡正反面翻转、答错/答对即时反馈 | **精准 DOM Patch**：仅修改受影响节点的 `textContent`、`classList`、`style`、`aria-*` 或局部子列表（如 `#search-results`） | **严禁执行 `app.innerHTML = ...` 或 `stage.innerHTML = ...` 重建整个当前视图！** |

### 铁律 2：持久壳层（Persistent Chrome）永不重建
- 顶部导航栏、底部 Tab 栏、滑动指示胶囊（Sliding Pill）、Toast 容器、弹窗根节点在应用初始化时**一次性挂载在固定壳层中**；
- 切 Tab 时只更新对应 Tab 按钮的 `aria-selected` 与滑动胶囊的 `transform: translateX(...)`，**绝不把顶栏或底栏放进每次重绘的模板字符串里销毁重建**！

### 铁律 3：闪卡正反面必须使用双面持久容器
- 闪卡组件挂载时同时渲染 `.flip-front` 与 `.flip-back` 两面在 `.flip-inner` 内；
- 点击「显示答案」或「返回题面」时，**仅切换 `.flip-scene.is-flipped` 类名**，触发丝滑 3D 翻牌，页面周围的进度条、波形、顶栏零抖动、零闪屏！

---

## 二、6 类语义化移动端动效库（Semantic Motion Choreography）

全部动效严格基于 GPU 合成属性（`transform`、`opacity`），配合 `prefers-reduced-motion: reduce` 完整降级。不同交互必须匹配对应的物理语义，严禁全站只用一种淡入！

### 动效 1｜真实 3D 实体翻牌（3D Card Flip）
- **适用**：知识闪卡正反面翻转、记忆卡片揭示。
- **物理感**：`perspective: 1200px` 景深 + 轻微弹性回稳曲线 `cubic-bezier(.28, 1.18, .44, 1)`，绝不使用僵硬线性或干瘪闪切。

```css
.flip-scene {
  perspective: 1200px;
  width: 100%;
}
.flip-inner {
  position: relative;
  width: 100%;
  transform-style: preserve-3d;
  transition: transform .52s cubic-bezier(.28, 1.16, .44, 1);
  display: grid; /* 双面共占同一网格单元格，自动取两面最大高度，零跳动！ */
}
.flip-scene.is-flipped .flip-inner {
  transform: rotateY(180deg);
}
.flip-face {
  grid-area: 1 / 1;
  backface-visibility: hidden;
  -webkit-backface-visibility: hidden;
}
.flip-back {
  transform: rotateY(180deg);
}
/* 防止背面未翻开时拦截焦点或点击 */
.flip-scene:not(.is-flipped) .flip-back { pointer-events: none; visibility: hidden; transition: visibility 0s linear .26s; }
.flip-scene.is-flipped .flip-front { pointer-events: none; visibility: hidden; transition: visibility 0s linear .26s; }
.flip-scene.is-flipped .flip-back { visibility: visible; transition: visibility 0s linear .12s; }
```

### 动效 2｜方向性视口滑移 & 卡堆飞出（Directional Slide & Deck Pop）
- **适用**：进入二级页（右进 `slide-in-right`）、返回上一级（左进 `slide-in-left`）、评分后切换下一张闪卡（旧卡左滑飞出 `card-fly-out` + 新卡从下层卡堆弹起补位 `card-deck-pop`）。

```css
@keyframes slide-in-right {
  from { opacity: 0; transform: translate3d(24px, 0, 0); }
  to   { opacity: 1; transform: translate3d(0, 0, 0); }
}
@keyframes slide-in-left {
  from { opacity: 0; transform: translate3d(-24px, 0, 0); }
  to   { opacity: 1; transform: translate3d(0, 0, 0); }
}
@keyframes card-fly-out {
  to { opacity: 0; transform: translate3d(-68px, -8px, 0) rotate(-4deg) scale(.95); }
}
@keyframes card-deck-pop {
  from { opacity: 0; transform: translate3d(0, 18px, 0) scale(.94); }
  to   { opacity: 1; transform: translate3d(0, 0, 0) scale(1); }
}
.anim-push     { animation: slide-in-right .26s cubic-bezier(.22, 1, .36, 1) both; }
.anim-pop-back { animation: slide-in-left .24s cubic-bezier(.22, 1, .36, 1) both; }
.anim-fly-out  { animation: card-fly-out .22s cubic-bezier(.4, 0, 1, 1) forwards; }
.anim-deck-pop { animation: card-deck-pop .32s cubic-bezier(.34, 1.36, .64, 1) both; }
```

### 动效 3｜滑动高亮指示胶囊（Sliding Pill Indicator）
- **适用**：顶部 3 格分段导航、控制台 4 模式切换、筛选条激活态。
- **物理感**：背景高亮块通过 `transform: translateX(calc(var(--active-idx) * 100%))` 真实物理滑动，绝不闪烁重建！

```css
.seg-control {
  position: relative;
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  padding: 4px;
  border-radius: 999px;
}
.seg-indicator {
  position: absolute;
  top: 4px;
  bottom: 4px;
  left: 4px;
  width: calc((100% - 8px) / 3);
  border-radius: 999px;
  transform: translate3d(calc(var(--idx, 0) * 100%), 0, 0);
  transition: transform .32s cubic-bezier(.34, 1.32, .64, 1);
  pointer-events: none;
  z-index: 0;
}
.seg-control > button { position: relative; z-index: 1; }
```

### 动效 4｜弹性数字跳动（Spring Number Tick）
- **适用**：点击 `+`/`-` 调节题数、星星数 `+1`、进度分母刷新。
- **用法**：局部改完 `el.textContent` 后，触发 `triggerAnim(el, 'anim-tick')`，仅数字本身做果冻微弹，整页纹丝不动！

```css
@keyframes number-tick {
  0%   { transform: scale(.86); }
  55%  { transform: scale(1.16); }
  100% { transform: scale(1); }
}
.anim-tick { animation: number-tick .26s cubic-bezier(.34, 1.56, .64, 1); }
```

### 动效 5｜正负即时物理反馈（Tactile Right / Wrong Feedback）
- **适用**：口算/字母答题选项、大小写配对、打卡成功。
- **规则**：答对触发果冻弹起 `anim-jelly-ok`；答错触发短促左右摇头 `anim-shake-no`（绝不弹 `alert` 打断心流）。

```css
@keyframes jelly-ok {
  0%   { transform: scale(1); }
  35%  { transform: scale(1.06, .94); }
  70%  { transform: scale(.98, 1.03); }
  100% { transform: scale(1); }
}
@keyframes shake-no {
  0%, 100% { transform: translate3d(0, 0, 0); }
  20%      { transform: translate3d(-7px, 0, 0); }
  45%      { transform: translate3d(6px, 0, 0); }
  70%      { transform: translate3d(-4px, 0, 0); }
}
.anim-jelly-ok { animation: jelly-ok .34s cubic-bezier(.34, 1.4, .64, 1); }
.anim-shake-no { animation: shake-no .32s cubic-bezier(.36, .07, .19, .97); }
```

### 动效 6｜吉祥物情绪微态 & 底部抽屉弹簧（Mascot Reactions & Sheet Spring）
- **适用**：吉祥物对用户答对/答错的即刻回应、底部抽屉/弹窗弹出。

```css
@keyframes mascot-hop {
  0%, 100% { transform: translate3d(0, 0, 0) scale(1); }
  35%      { transform: translate3d(0, -10px, 0) scale(1.04, .96); }
  70%      { transform: translate3d(0, 2px, 0) scale(.97, 1.03); }
}
@keyframes mascot-tilt {
  0%, 100% { transform: rotate(0deg); }
  30%      { transform: rotate(-7deg); }
  70%      { transform: rotate(5deg); }
}
@keyframes sheet-up {
  from { opacity: 0; transform: translate3d(0, 36px, 0) scale(.97); }
  to   { opacity: 1; transform: translate3d(0, 0, 0) scale(1); }
}
.anim-mascot-hop  { animation: mascot-hop .42s cubic-bezier(.34, 1.48, .64, 1); }
.anim-mascot-tilt { animation: mascot-tilt .38s ease-in-out; }
.anim-sheet-up    { animation: sheet-up .3s cubic-bezier(.22, 1.12, .36, 1) both; }
```

### 通用局部动效重触发工具函数（单行 JS 即可复用）

```js
function triggerAnim(el, cls) {
  if (!el) return;
  el.classList.remove(cls);
  void el.offsetWidth; // 仅对单个目标节点重置动画帧，零整页重绘
  el.classList.add(cls);
}
```
