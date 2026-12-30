# Design System Specification Template (`DESIGN.md` — Fangao v3.0)

> 基于 **4-Tier Tokens（T0–T3）× 不可变移动端底座 × 主题 House Rules** 标准编写。

## 1. Visual Metaphor & Scope（核心世界观与页面清单）
- **风格 ID**：`<slug>`（来源：`themes/<slug>.md` 或参考素材）
- **视觉隐喻**：一句话定义材质、光线与情绪（例如：“鼠尾草亚麻书桌上的活页笔记本”）
- **覆盖范围**：列出全部视图、持久壳层、弹层、空错态与完成态

## 2. Information Hierarchy & Copy Diet（四级分层与防噪清单）
- **L1 一级常驻**：当前唯一焦点 + 唯一 Primary CTA（`52px`）
- **L2 二级按需**：目录、搜索、统计、图鉴（密集视图开启 `data-density="calm"`）
- **L3 三级低频**：重置、设置收进 `<details>` 或二级确认弹窗
- **L0 清零项**：列出已删除的防御性废话与重复标题

## 3. Four-Tier Token Contract（T0–T3 令牌）
- **T0 材质原生色板**：基底画布、3+ 表面色、7 支功能墨水色、纯装饰色隔离区、有色阴影基色 `--shade-rgb`
- **T1 语义角色映射**：`--bg`, `--surface`, `--ink`, `--interactive`, `--primary`, `--highlight`, `--danger`, `--ok`, `--border`, `--focus`
- **T2 匠心旋钮**：倾斜上限、笔触/描边强度、套印偏移、阴影倍率与 `calm` 降噪值
- **T3 物理几何与动效时钟**：`375/390px` 基准、桌面端 `440–480px` 居中、字号阶梯、`52px / 44px` 触控下限、命名时长表与 `--motion` 总开关

## 4. WCAG Contrast Ledger（对比度实测账本）
| 组合 | 实测比值 | 最低门槛 | 备注 |
|---|---|---|---|
| 主墨 on 主纸面 | `≥ 7:1` | `4.5:1` | 正文与标题 |
| 按钮文字 on 主按钮底 | `≥ 4.5:1` | `4.5:1` | Primary CTA |
| 交互色 on 主纸面 | `≥ 4.5:1` | `4.5:1` | 链接与用户输入 |
| 主纸面 vs 底布 | `≥ 1.6:1` | `1.6:1` | 表面层次清晰度 |

## 5. Structural States & Components（五态结构化反馈与零漂移）
- 明确 `rest / hover / pressed / focus / disabled` + `checked / invalid` 的物理形态差异；
- 所有装饰层与布局绝对解耦（`pointer-events: none; aria-hidden="true"`，纸斜字不斜，确定性种子）。

## 6. Theme House Rules（风格红线与验收项）
- 明确本风格的绝对禁用项（圆角边界、禁用冷灰阴影、禁用 `feTurbulence`、禁用 `Math.random()`、禁用系统 Emoji 与纯黑 `#000000`）。
