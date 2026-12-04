# PPT 专项

PPT 默认走 `oil-slide`。本工作流只负责把 PPT 任务接进来、定契约、设停点、验收和交付；视觉定调、设计稿、HTML 还原、PPTX 编译和双端核验按 `oil-slide` 执行，不在这里复制第二套规则。

先读：

- `oil-slide/SKILL.md`：模式、开始前门禁、五条设计原则和主流程。
- `oil-slide/references/brand-and-canvas.md`：品牌调研、画幅和构图。
- `oil-slide/references/prompt-compiler.md`：6 段提示词、母图派生和生图纪律。
- `oil-slide/references/restore-and-pptx.md`：素材路由、像素量测、HTML 与 PPTX 交付。
- `oil-slide/references/art-directions.md`：画风方向和容易显土的方向。

`oil-slide` 的实际安装位置以宿主为准；先解析技能目录，不要把本机路径写进流程。下文用 `<oil-slide>` 表示该目录，`<wf-office>` 表示本技能目录。

## 目录

- 开工前检查
- 1. 先判断任务
- 2. 写 PPT 契约
- 3. 调研、大纲与画风方向
- 4. 设计稿与确认
- 5. 还原 HTML 与按需 PPTX
- 6. 交付
- 另见：翻新、3:4/9:16/1:1 图文、常见故障、验收清单 → [ppt-cases.md](ppt-cases.md)

## 开工前检查

先跑一次预检，确认 PPT 主链路需要的技能和依赖：

```text
py -3 <wf-office>/scripts/check_ppt_env.py --json
```

| 结果 | 处理 |
| --- | --- |
| `ok: true`，无提醒 | 可以走完整 PPT 流程 |
| `ok: true`，只有 LibreOffice 提醒 | 可做 HTML 和 PPTX 结构核验；PPTX 视觉核验必须标注未完成 |
| `ok: false` | 先补 `oil-slide` 或 Python 依赖，不开始设计稿 |
| `oil_slide: null` | 运行 `npx skills add oil-oil/oil-slide` |
| Node 低于 22 或缺失 | 用宿主生图工具；两种都没有时转“仅提示词”模式 |

系统依赖的安装与检查命令见 [environment](environment.md) 的「系统依赖」表。

## 1. 先判断任务

| 任务 | 走法 | 停点 |
| --- | --- | --- |
| 新建 16:9 汇报、课件、发布会或技术分享 | `oil-slide` 默认两段式：调研与大纲 → 2–3 个画风方向 → 整套设计稿 → 确认交付方式 → HTML/PPTX | 大纲与方向、整套设计稿、交付方式 |
| 翻新已有 `.pptx` | 备份原稿 → `extract_pptx.py` 拆文字/表格/备注/嵌入图 → 盘点可复用内容 → 重新设计 → 核验 | 拆解清单、设计方向、是否保留原结构 |
| 只改复杂母版或模板里的少量内容 | `presentations`，不做整份重做 | 改动范围和模板约束 |
| 3:4 小红书图文、9:16 竖屏、1:1 方形 | `oil-slide` 设计稿 → 默认只要图片；需要改字时才还原 HTML/PPTX | 画幅、页数、是否只要图片 |
| 只要 HTML 网页演示 | `oil-slide` 步骤 1–5，`--skip-pptx` | HTML 核验通过即止 |
| 没有生图环境，只要提示词 | `oil-slide` 仅提示词模式 | 提示词包交付 |
| 只重绘某一页 | 只重做指定页，重新跑该页与受影响页的核验 | 单页复验 |
| 已有逐页大纲,要逐页状态管理、批量验收或离线放映 | `oil-ppt`:按 `status` 返回的 `next` 推进,用 starter 选版式逐页生成;需要 PowerPoint 时才 `export-pptx` | 逐页清单、整套预览、导出范围 |

默认只走 `oil-slide`，由它负责视觉定调和从图还原。`oil-ppt` 走另一条工序:输入是已确认的逐页大纲，需要逐页状态管理、批量验收或离线放映时用;用户点名或已有 `oil-ppt` 项目续做时同样用;`presentations` 只用于模板绑定、复杂母版小修、Spaces 或 Google Slides 等明确目标。不要把三条路径并列推荐。

## 2. 写 PPT 契约

PPT 契约比 Word 多几项硬信息，动手前先补齐：

| 项目 | 要确认什么 |
| --- | --- |
| 场合 | 课堂汇报/答辩、教学课件、工作汇报、发布会、技术分享、口播视频配图、社交图文 |
| 受众与目的 | 谁看、看完要做什么决定或记住什么 |
| 时长与页数 | 讲多久、默认页数、必须覆盖的重点 |
| 画幅 | 16:9、3:4、9:16、1:1；演示默认 16:9 |
| 品牌与素材 | 官网/README、Logo、吉祥物、品牌色、产品截图、真实照片、旧 PPT |
| 事实与来源 | 关键数字、日期、机构名、引用；没有来源的标“待核实” |
| 交付方式 | 只要图片、可编辑 HTML、原生 `.pptx`，或三者都要 |
| 可编辑性 | 文字是否必须能改；图表是否要原生；是否需要演讲备注 |
| 动画 | 默认静态；只有明确要求时才做转场或入场动画 |
| 模板约束 | 是否必须沿用单位模板、母版、字体或页脚 |
| 原稿 | 原文件在哪，是否允许覆盖；默认不覆盖 |
| 验收人 | 谁看、看哪些页、怎样算通过 |

需求宽泛且缺少“场合、受众与目的、页数或重点、视觉气质或必含素材”中两项以上时，先问 2–3 个短问题，问完停下，不先调用生图。需求已经明确或用户说“直接做/你来定”时再推进。

## 3. 调研、大纲与画风方向

### 3.1 品牌先行

涉及真实产品、品牌、公司、开源仓库或人物时，出任何封面候选前先完成：

1. 打开官方网站或仓库 README，截 `1440×900` 实屏到 `assets/brand/homepage.png`。
2. 采集官方 Logo、吉祥物和真实品牌色；找不到就明确写“未取得”，不凭空编造。
3. 用 `brand_ref.py` 生成品牌参考卡和透明 Logo：

```text
py -3 <oil-slide>/scripts/brand_ref.py --logo <logo.svg|png> --name "<品牌名>" --colors "#HEX:用途,..." --out-card assets/brand/brand-ref.png --out-logo-png assets/brand/logo-4x.png
```

每个封面候选都必须带品牌：品牌色作强调色或底色，Logo/吉祥物作为参考图传入，并在提示词里写明它的角色。三个候选的差别在图像媒介和视觉点子，不在“是否使用品牌”。

### 3.2 大纲

大纲给用户看，每页只写：

- 这一页的核心结论。
- 观众主要看见什么画面。
- 必须出现的事实、数字或素材。
- 预计生图张数。

页数按场合和时长定；用户没给页数时，在大纲里提出一个建议页数并等确认。一页只讲一件事，不要为了显得完整而加总结页，也不要把制作备注、口播安排和核验清单写进页面。

观众可见文案先按 `oil-tone` 的可读性规则压一遍：标题写结论，正文只留必要信息；不要为了顺口加事实、删限制或把来源藏掉。

### 3.3 画风方向

没有现成风格参考时，先做 2–3 个真正不同的封面方向，再锁定 `style_dna`：

- 方向之间要在图像媒介和视觉点子上不同，不是同一张图换三个强调色。
- `style_dna` 写清统一材质底色、主墨色/中性灰阶、一个强调色、排字方式和能画东西的图像媒介。
- 有品牌吉祥物时，整套主角默认用该吉祥物；没有品牌时再按题材选原创角色、负空间插画、双色调网点摄影、蓝晒、银盐黑白、工业爆炸图等方向。
- 不用毛毡/纺织拼贴玩偶、彩绘陶瓷小人或怀旧做旧手工；只有手里有真实照片或产品时才把真实摄影列为候选。

**停点：** 用户确认大纲和画风方向后，才批量生成整套设计稿。

### 3.4 生图工具与费用

开始出图前先读 `oil-slide` 的生图偏好，并确认宿主有没有原生生图工具：

```text
node <oil-slide>/scripts/oiloil-image.mjs pref
```

- 偏好是 `host`：用宿主生图工具。
- 偏好是 `oiloil` 且已登录：用随附脚本；余额不足或未登录时改用宿主工具并提醒一次，不改偏好。
- 偏好未设置：在确认大纲或方向时问一次，把 Oil Slide 生图列为第一个并说明“每张 4 积分、新账号送 100、尺寸和参考图更稳”；宿主工具不耗积分，但不同宿主对尺寸和参考图支持不一。
- 用户说“你定”时默认宿主工具；两种都没有时转“仅提示词”模式。

批量生图前说明预计张数和费用，不在未确认时消耗积分。令牌只放本机配置，不写进项目、Skill 或对话。

## 4. 设计稿与确认

按 `oil-slide` 的 6 段提示词和固定设计基线出图：

1. `s1.png` 是封面，也是整套母图；先看图确认，再派生后续页。
2. `s2..sN.png` 以 `s1.png` 为图 1，写明“保留同一个世界、同一个主角、同一种画法、配色与光线；文字、版面和构图完全重新设计”，再写本页镜头。
3. 背景有结构时，另做 `bg-plate.png` 锁背景；纯平涂底色才允许复用母底板。
4. 每批不超过 4 路并发生成；用 `prepare_plate.py stitch` 拼 2×2 总览。
5. 逐页看原图，不只看 2×2 缩略图。检查风格统一、版式多样、标题层级、品牌存在感和是否有模板杂物。

**停点：** 整套设计稿确认后，先问交付方式：

- **只要图片**：导出 `dist/images/01..NN.png` 和 `dist/images.zip`，结束。
- **还原成可编辑网页/PPTX**：继续步骤 5。
- 16:9 演示默认推荐还原；3:4、9:16、1:1 社交图文默认推荐只要图片；用户之后仍可补做还原。

## 5. 还原 HTML 与按需 PPTX

### 5.1 四路素材路由

| 路径 | 视觉元素 | 做法 |
| --- | --- | --- |
| 1 | 满版氛围、光影、油膜、纸纹底图 | 复用 `bg-plate.png`；个别页不同时生成无字净板，不用淡 CSS 渐变假造 |
| 2 | 设计稿里画出来的物件：角色、插画、图标、立体物件、微缩界面 | 每页图生图重画成透明素材，不从设计稿上直接裁 |
| 3 | 照片、截图、地图等必须保持原样像素的图像 | `crop_asset.py` 本地坐标裁切；不整块裁带多行正文的卡片 |
| 4 | 可编辑文字、表格、清晰几何图表、流程框 | 原生 HTML/CSS/SVG；编译成 PPTX 原生形状 |

### 5.2 量测与壳组装

写 HTML 前先逐页看清原图，再量测：

```text
py -3 <oil-slide>/scripts/measure_slide_layout.py --ref-dir assets/reference --out verify/layout-skeleton.json --json
```

按量测出的背景色、标题字高、内容包围盒和外边距写单页片段，不靠目测猜字号。用 `deck_shell.py` 组装，不手写 150 行重复舞台代码：

```text
py -3 <oil-slide>/scripts/deck_shell.py --input fragments.json --out web/index.html --json
```

### 5.3 HTML 核验

```text
py -3 <oil-slide>/scripts/verify_deck.py --html web/index.html --ref-dir assets/reference --out-dir verify --skip-pptx --json
```

重点看 `verification_ok`、`fidelity_issues` 和并排对比图。只要 `verification_ok` 为 `false`，任务就未完成，必须按报错修完再复验。

### 5.4 PPTX 编译与双端核验

只有用户需要 PowerPoint 时才编译：

```text
py -3 <oil-slide>/scripts/html_to_pptx.py --html web/index.html --out dist/deck.pptx --audit
py -3 <oil-slide>/scripts/verify_deck.py --html web/index.html --pptx dist/deck.pptx --ref-dir assets/reference --out-dir verify --json
```

PPTX 视觉核验优先 LibreOffice（`soffice`），macOS 可回退 Keynote + `pdftoppm`。没有渲染器时：

- 可加 `--no-render` 只做结构、文字、页数和可打开性审计；此时 `verification_ok` 为 true 也只代表结构通过，不代表视觉通过。
- 必须在交付说明里写“PPTX 视觉核验未完成”，不能声称双端通过。
- 如果本机有 PowerPoint/WPS，可人工逐页打开检查并截图；报告要写明是人工核验，不冒充自动双端核验。
- 需要正式交付时先安装 LibreOffice 或改用有 PowerPoint 的机器复核。

默认 `theme.motion: "none"`。用户明确要动画时才用 `refined` 或 `cinematic`，并同时检查 HTML 与 PPTX 的转场/入场是否一致。

## 6. 交付

### 只要图片

```text
py -3 <oil-slide>/scripts/export_images.py --deck . --ratio 16:9 --json
```

检查画幅比例、分辨率、文件名顺序和 `dist/images.zip`。3:4 画布为 `1080×1440`，生图尺寸 `1104×1472`；9:16 为 `1080×1920`，生图 `864×1536`；1:1 为 `1440×1440`，生图 `1024×1024`。

### 可编辑 HTML

- 单文件可离线打开，资源不 404。
- 键盘、触屏和 `?slide=N` 翻页正常。
- 打印/另存 PDF 时按页分页，没有黑边和缩放错位。

### 原生 PPTX

- 页数、画幅和 `13.33×7.5 in`（16:9）等尺寸正确。
- 标题、正文、数字、表格是真实文本，不是整页截图。
- 图表、卡片、细线、强调条是原生形状或可编辑对象。
- 字体在目标机器可显示；缺失时使用 `oil-slide` 的字体回退，并列出替代字体。
- 图片不变形、不模糊、不裁掉主体；没有溢出、遮挡和跨页断裂。
- 在 PowerPoint/WPS 中实际打开，保存后重新打开仍正常。

### 交付报告

```text
文件：最终 PPTX / HTML / 图片目录与路径
内容：已核实 / 待核实 / 未取得
设计：风格方向、页数、画幅、品牌资产
可编辑性：文字 / 图表 / 形状 / 备注
核验：HTML verification_ok / PPTX verification_ok / 渲染器
原稿：是否保留，输出是否为副本
未完成：没有做的验证与原因
```

翻新、3:4/9:16/1:1 图文、常见故障和验收清单见 [ppt-cases.md](ppt-cases.md)。
