# Looseleaf 内置矢量素材与引擎速查表（v3.1）

> 所有素材均来自 `assets/looseleaf/art-data/`（MIT License），通过 `python3 scripts/looseleaf_bundle.py` **按需抽取内联**，严禁手写简版 SVG 替代已有内置图标！

## 快速检索命令
```bash
python3 scripts/looseleaf_bundle.py --search <关键词>          # 按名或标签搜全库
python3 scripts/looseleaf_bundle.py --list icons|doodles|stickers|scenes|mascots
```

## 一、160 个手绘 UI 图标（`LooseleafArt.icon(name, { size, tone, accent })`）
支持 Lucide 同名别名（如 `home`→`house`, `trash-2`→`trash`, `bar-chart-3`→`chart-column`, `check-circle-2`→`circle-check`）。

`archive`, `arrow-down`, `arrow-left`, `arrow-right`, `arrow-up`, `arrow-up-down`, `arrow-up-right`, `asterisk`, `audio-lines`, `audio-waveform`, `badge-check`, `ban`, `bell`, `bold`, `book-open`, `bookmark`, `bot`, `bug`, `calculator`, `calendar`, `calendar-check`, `calendar-days`, `calendar-plus`, `camera`, `chart-column`, `chart-line`, `chart-pie`, `check`, `chevron-down`, `chevron-left`, `chevron-right`, `chevron-up`, `chevrons-left`, `chevrons-right`, `chevrons-up-down`, `circle`, `circle-alert`, `circle-check`, `circle-dot`, `circle-minus`, `circle-play`, `circle-plus`, `circle-question-mark`, `circle-user`, `circle-x`, `clipboard`, `clock`, `cloud`, `code`, `command`, `copy`, `credit-card`, `dollar-sign`, `dot`, `download`, `ellipsis`, `ellipsis-vertical`, `external-link`, `eye`, `eye-off`, `face-slightly-smiling`, `file`, `file-code`, `file-plus`, `file-text`, `film`, `flag`, `folder`, `folder-open`, `folder-plus`, `frame`, `gift`, `git-branch`, `globe`, `grip-vertical`, `headphones`, `heart`, `hourglass`, `house`, `image`, `inbox`, `info`, `italic`, `key-round`, `layout-dashboard`, `layout-grid`, `life-buoy`, `lightbulb`, `link`, `list`, `list-filter`, `loader`, `loader-circle`, `lock`, `log-in`, `log-out`, `mail`, `mail-check`, `map`, `menu`, `message-circle`, `message-square`, `mic`, `minus`, `moon`, `music`, `octagon-alert`, `octagon-x`, `panel-left`, `panel-left-close`, `panel-left-open`, `paperclip`, `pause`, `pencil`, `play`, `plus`, `receipt`, `redo-2`, `repeat`, `rotate-ccw-clock`, `rotate-cw`, `save`, `search`, `send`, `settings`, `settings-2`, `share`, `shield-alert`, `shield-check`, `shopping-cart`, `shuffle`, `skip-back`, `skip-forward`, `slash`, `sliders-horizontal`, `sparkles`, `square`, `square-check`, `square-terminal`, `star`, `sun`, `table`, `tag`, `terminal`, `timer`, `trash`, `trending-down`, `trending-up`, `triangle-alert`, `underline`, `undo-2`, `upload`, `user`, `user-plus`, `users`, `video`, `volume-2`, `volume-off`, `wallet`, `x`

## 二、48 个手绘小涂鸦（`LooseleafArt.doodle(name, { size, accent })`）
用于装饰点缀、标题旁小图案、空状态轻量陪伴。

`arrow-block`, `arrow-bounce`, `arrow-loop`, `arrow-swoop`, `asterisk-burst`, `balloon`, `book`, `cat-face`, `cloud`, `confetti`, `corner-flourish`, `corner-vine`, `crown`, `cup`, `dotted-trail`, `exclaim-burst`, `eye`, `feather`, `fish`, `flower`, `heart`, `house`, `key`, `leaf`, `light-bulb`, `lightning`, `moon`, `mushroom`, `music-note`, `paper-plane`, `pencil`, `radial-burst`, `rain-cloud`, `smiley`, `sparkle`, `sparkle-trio`, `spiral`, `sprout`, `squiggle-border`, `star`, `sun`, `swirl`, `tree`, `tulip`, `umbrella`, `underline-flourish`, `underline-scribble`, `wave`

## 三、96 个彩色模切贴纸与印章（`LooseleafArt.sticker(name, { size, peel, shadow })`）
自带白色模切边与短落影，含橡皮印章与成就勋章。

`a-plus`, `acorn-pair`, `arrow-curved`, `arrow-down-bounce`, `arrow-striped`, `astronaut-helmet`, `avocado-half`, `balloon-bunch`, `bee`, `beta`, `boba-tea`, `bunny`, `cactus`, `cake-slice`, `calculator`, `cat-loaf`, `cherries`, `cloud-smile`, `coffee-to-go`, `comet`, `cookie-bitten`, `cool-shades`, `cupcake`, `cursor-click`, `desk-lamp`, `done`, `donut`, `envelope-heart`, `exclamation-badge`, `eyes-look`, `fireworks`, `first-place`, `fox`, `frog`, `ghost-boo`, `gift-wrapped`, `hand-point-right`, `hand-point-up`, `heart-eyes`, `highlighter`, `hundred`, `ice-cream-cone`, `laptop-open`, `lemon-slice`, `magnifier`, `monstera-leaf`, `moon-sleepy`, `new`, `notebook`, `number-one`, `ok`, `owl`, `party-popper`, `pencil-cup`, `pizza-slice`, `popcorn-tub`, `potted-plant`, `pro`, `puppy`, `question-badge`, `rainbow`, `raindrop-pal`, `rating-five`, `ringed-planet`, `rocket`, `ruler`, `sale`, `scissors`, `scribble-circle`, `shocked`, `sleepy`, `smiley`, `snowflake`, `stamp-approved`, `stamp-draft`, `stamp-member`, `stamp-new`, `stamp-paid`, `stamp-received`, `stamp-urgent`, `stamp-void`, `stapler`, `storm-cloud`, `sun-shades`, `sunflower`, `tape-roll`, `teacup`, `thinking-face`, `thumbs-up`, `turtle`, `twenty-four-seven`, `ufo`, `watering-can`, `wink-tongue`, `wip`, `wow`

## 四、14 个空状态 / 结果插画场景（`LooseleafArt.scene(name, { size })`）
用于空错题本、搜索无结果、通关庆祝、离线提示等。

`coming-soon`, `empty-inbox-zero`, `empty-no-data`, `empty-no-results`, `error-404`, `error-500`, `first-run`, `loading`, `no-notifications`, `offline`, `permission`, `search-start`, `success`, `upload`

## 五、15 个手绘小铅笔吉祥物姿势（`LooseleafArt.mascot(pose, { size, shadow })`）
铅笔小人不同情绪与道具姿势，适合 K12 伴学与鼓励。

`carry`, `celebrate`, `halt`, `idle`, `oops`, `peek`, `point`, `search`, `shrug`, `sketch`, `sleep`, `think`, `unplug`, `wave`, `write`

## 六、手绘图表（`charts-ink.js` -> `LooseleafCharts`）
- `LooseleafCharts.xy({ w, h, kind: "bar"|"line"|"area"|"scatter", xKey, rows, series, grid, notes, refs, bands })`
- `LooseleafCharts.pie({ w, h, donut: true|false, items: [{ name, value }] })`
- `LooseleafCharts.radar({ w, h, axes, series: [{ name, values }] })`
- `LooseleafCharts.gauge({ w, h, value, min, max })`
- `LooseleafCharts.radial({ w, h, items: [{ name, value, max }] })`
- `LooseleafCharts.spark({ w, h, values, variant: "line"|"area"|"bar" })`
- `LooseleafCharts.heat({ w, h, weeks, rows: [{ date, value }] })`（学习打卡热力图）
- `LooseleafCharts.tally({ w, h, rows: [{ name, count }] })`

## 七、趣味微件与手绘互动（`widgets-ink.js` -> `LooseleafWidgets`）
- `LooseleafWidgets.confettiBurst(host, { count, originX, originY, duration })` — 纸片/星星/彩带撒花庆祝（自动尊重 `--motion`）
- `LooseleafWidgets.startBoil(renderFrame, { seed, fps, frames })` — 手绘线条定格微颤动效
- `LooseleafWidgets.tallySvg(count, { height, tone })` — 5 笔一组手绘正字/竖杠计数
- `LooseleafWidgets.marginBracketSvg({ w, h, kind: "curly"|"square" })` — 页边批注花括号
- `LooseleafWidgets.arrowSvg({ w, h, direction, curve: "straight"|"curved"|"curl", head, tone })` — 手绘箭头
- `LooseleafWidgets.ribbonSvg({ w, h, variant: "banner"|"swallow"|"flag", tone })` — 缎带横幅
- `LooseleafWidgets.sealSvg({ variant, mark: "star"|"check", tone, size })` — 10 种成就印章（`scallop|starburst|rosette|medal|shield|plate|ticket|tag|ring|wax`，需附带 `--with-seals`）
- `LooseleafWidgets.mountSketchpad(el, { width, height, tool, color, size, guideSvg, onChange })` — 5 支真实笔触（`felt|brush|pencil|marker|highlighter`）+ 橡皮擦手写描红/草稿画板
