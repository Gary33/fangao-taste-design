# 严选内置风格库总览（Curated Theme Library v3.2）

> 本库坚持 **「宁缺毋滥、逐套精雕」** 原则：每一套收录的主题都严格按照 [theme-spec-architecture.md](../references/theme-spec-architecture.md) 完成 **8 维全量规范、WCAG 2.1 AA/AAA 对比度校准、`calm` 降噪档、可复用 CSS 令牌包与主题专属红线（House Rules）**，开箱即用，无需再次上传参考图。

---

## 当前已收录 5 套精选风格

| # | 风格 ID | 中文名 | 视觉灵魂与标志元素 | 预制资产与脚本 | 规范文档 |
|---|---|---|---|---|---|
| 1 | `looseleaf` | **手写纸质感** | 鼠尾草亚麻书桌 + 冷压/索引纸 + 真实笔触颗粒引擎 + 160 手绘图标 / 涂鸦 / 贴纸 / 场景 / 吉祥物 + 手绘图表 + 趣味微件 | `assets/looseleaf/` + `scripts/looseleaf_bundle.py` | [looseleaf.md](./looseleaf.md) |
| 2 | `sunny-giggle` | **温暖儿童** | 向日葵暖阳画布 + 奶油白厚圆角卡 + 可可棕墨水 + 暖橘红胶囊主钮（AA 4.97:1）+ 钴蓝高亮焦点 | `assets/themes/sunny-giggle.css` + `scripts/theme_bundle.py` | [sunny-giggle.md](./sunny-giggle.md) |
| 3 | `storybook-meadow` | **缤纷多彩** | 晴空水彩蓝画布 + 天蓝双框奶油画纸卡 + 胡桃棕墨水 + 光泽草绿立体糖果主钮（AA 5.17:1）+ 六色水彩统计条 | `assets/themes/storybook-meadow.css` + `scripts/theme_bundle.py` | [storybook-meadow.md](./storybook-meadow.md) |
| 4 | `mint-breeze` | **蓝绿清爽** | 冰青薄荷斜向微渐变 + 澄澈雾白发丝边卡 + 石墨炭黑墨水（AAA 15.34:1）+ 曜石黑胶囊主钮 + 等宽单线图标 | `assets/themes/mint-breeze.css` + `scripts/theme_bundle.py` | [mint-breeze.md](./mint-breeze.md) |
| 5 | `dreamy-forest` | **梦幻森林** | 樱花奶霜粉画布 + 珍珠奶白双霜边卡 + 焦糖可可墨水 + 草莓玫瑰光泽主钮（AA 4.71:1）+ 五色马卡龙双边瓷砖 | `assets/themes/dreamy-forest.css` + `scripts/theme_bundle.py` | [dreamy-forest.md](./dreamy-forest.md) |

---

## 场景选型速查表（快速决策）

| 业务 / 学段场景 | 首选推荐风格 | 备选风格 | 核心原因 |
|---|---|---|---|
| **初中 / 高中知识闪卡、历史/语文/英语笔记复习** | `looseleaf`（手写纸质感） | `mint-breeze`（蓝绿清爽） | 强学科笔记本代入感、高密度目录可读性极佳 |
| **幼小衔接 / 小学低年级口算、字母探险、拼读闯关** | `sunny-giggle`（温暖儿童） | `dreamy-forest`（梦幻森林） | 暖阳高活力激励，按钮饱满易点，零冷硬压迫感 |
| **自然观察课、少儿百科科普、低龄绘本跟读** | `storybook-meadow`（缤纷多彩） | `sunny-giggle`（温暖儿童） | 水彩画纸双框与故事书质感天然契合自然与绘本 |
| **专注背词、心情手记、错题复盘、轻效率微工具** | `mint-breeze`（蓝绿清爽） | `looseleaf`（手写纸质感） | 极简清透、超高 AAA 对比度，长时阅读零干扰 |
| **绘本馆首页、儿歌童谣、星星成长激励乐园** | `dreamy-forest`（梦幻森林） | `storybook-meadow`（缤纷多彩） | 马卡龙双边功能瓷砖与童话陪伴感最适合多模块乐园 |

---

## 使用与扩展规则

1. **已收录风格直接调用**：
   - 选用 `looseleaf` → 读取 [looseleaf.md](./looseleaf.md)，使用 `scripts/looseleaf_bundle.py` 按需打包引擎与资产；
   - 选用 `sunny-giggle` / `storybook-meadow` / `mint-breeze` / `dreamy-forest` → 读取对应 `themes/<slug>.md`，使用 `scripts/theme_bundle.py --theme <slug>` 一键输出标准移动端底座 + 校准令牌 CSS；
   - 交付前统一运行 `python3 scripts/audit_theme.py <目标文件.html>`（自动识别当前主题并核验 WCAG AA、移动锁死与风格红线）。
2. **沉淀第 6+ 套新风格时**：先按 [theme-spec-architecture.md](../references/theme-spec-architecture.md) 补全 8 维规范与 WCAG 实测对比度，经用户验收后再写入 `themes/<new-slug>.md`、`assets/themes/<new-slug>.css` 并登记到本表。
3. **不变量优先**：所有 5 套风格全部共享 [mobile-ergonomics.md](../references/mobile-ergonomics.md)（99% 移动端人体工学 + 零按钮漂移）与 [motion-and-rendering.md](../references/motion-and-rendering.md)（零闪烁局部渲染 + 6 类语义微动效）。
