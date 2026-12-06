---
name: wf-office
description: "办公文档工作流，覆盖 Word 与 PPT：写报告、会议纪要、方案、说明书、正式文件、知识笔记和已有文档修订；制作汇报、课件、发布会、技术分享等演示文稿，支持 16:9 PPTX、3:4 图文卡片、旧 PPT 翻新与可编辑 HTML。触发场景：Word、DOCX、PPT、PPTX、幻灯片、演示文稿、课件、汇报、报告、纪要、方案、说明书、公文、笔记整理、排版、校对、文档修订、图表、3:4 图文。Word/一般文档走文档契约与渲染验收，PPT 以 oil-slide 为主；学习材料调用 learning-material-design；不用于纯界面设计、代码开发或学习过程管理。"
metadata:
  version: "0.0.1"
---

# 办公文档工作流

先定文档契约，再做样章或设计稿，最后按页面和文件回读验收。Word 与 PPT 是两条主交付线；PDF、Excel 和在线协作文档沿用同一套验收。
> 开工先跑 `py -3 scripts/check_deps.py --bootstrap`：齐全只回一行，缺项按提示装；之后不重复全量检查，真正缺依赖时跑 `--need 名字`。

## 什么时候用

整段按这里走：写报告、纪要、方案、说明书、通知或正式文件；修改已有 Word；把散乱材料整理成可读文档；制作知识笔记、学习材料或培训材料；给 Word 加图表；制作汇报、课件、发布会、技术分享或口播幻灯片；翻新旧 PPT；制作 3:4、9:16、1:1 图文卡片；交付可编辑 HTML、原生 `.pptx` 或整套图片；长文需要目录、页码、题注和交叉引用；Word 转 PDF 或检查 PDF 版式。

不走：只做网页、界面或视觉设计，交给 `wf-design`；只写代码或系统功能，交给 `wf-vibecode`；只做学习计划、教材定位、题目讲解和掌握记录，交给 `wf-study`；只整理 Git 或发布仓库，交给 `wf-github-ops`。

## 先分档

| 档位 | 适用情况 | 最少路径 |
| --- | --- | --- |
| 快改 | 错字、一个段落或一个明确字段 | 读原文 → 局部修改 → 回读受影响页面 |
| 标准文档 | 一份报告、纪要、方案或说明 | 文档契约 → 结构 → 样章 → 制作 → 渲染验收 |
| 长文或正式文件 | 多章节、多人材料、公文、目录/题注/交叉引用 | 上述路径 + 章节地图 → 分片制作 → 逐片审查 → 全文集成 |
| PPT 演示 | 新建汇报、课件、发布会、技术分享或翻新旧 PPT | PPT 契约 → 调研/大纲 → 画风方向 → 整套设计稿 → HTML/PPTX → 双端核验 |
| PPT 图文 | 3:4、9:16、1:1 社交图文 | 契约 → 大纲/设计稿 → 默认只要图片；需要改字再还原 |
| 批量或在线 | 多文件转换、批量排版、云文档协作 | 样本和 dry-run → 批量执行 → 回读核对 |

已有模板或单位规范优先沿用，不另行发明一套版式；没有明确规范时才用本工作流的默认规则。

## 阶段

| 阶段 | 做什么 | 用哪个技能 | 产出 |
| --- | --- | --- | --- |
| 1 | 判断任务 | `vibehub`；必要时 `oil-explore` | 任务判断与路径 |
| 2 | 写文档契约 | `oil-tone` | 契约 |
| 3 | 内容、图表与 PPT 方向 | `learning-material-design`、图表、`oil-slide`、`public-document-layout-master` | 章节/页面与方向 |
| 4 | 样章或设计稿 | `documents`、图表脚本、`oil-slide` | 样章、设计稿 |
| 5 | 分片制作 | `documents`、`oil-tone`、`oil-slide` | Word/PPT 产物 |
| 6 | 分片审查 | `documents`、`pdf`、`oil-slide` | 问题清单、核验 |
| 7 | 集成交付 | `documents`、`pdf`、`oil-slide` | 最终文件 |

阶段 4 是停点：长文先确认一段样章，正式文件先确认一页版式和标题层级；PPT 先确认大纲与 2–3 个画风方向，再确认整套设计稿。不要等全文或整套做完才发现方向错误。

## 按任务选路径

| 任务 | 路径 |
| --- | --- |
| 新建报告、纪要或方案 | 文档契约 → 样章 → 全文 → 渲染验收 |
| 修改已有文件或只改格式 | 保留原稿 → 限定范围 → 局部修改 → 渲染对比 |
| 资料成文或笔记 | 来源与目标 → 结构 → 成文 → 回读 |
| 图表或 PDF | 数据/版式确认 → 生成 → 最终页面检查 |
| 新建 PPT | PPT 契约 → 调研与大纲 → 2–3 个画风方向 → 整套设计稿 → 确认交付方式 → HTML/PPTX → 双端核验 |
| 翻新旧 PPT | 原稿备份 → `extract_pptx.py` 拆解 → 保留可用实图与事实 → 重新设计 → 核验 |
| 模板内少量修改 | `presentations`，不做整份重做 |
| 3:4 / 9:16 / 1:1 图文 | 契约 → 大纲与设计稿 → 默认只要图片；需要改字再还原 |

校对、云端编辑和各任务详细停点见 [playbook](references/playbook.md)。

## 三条专项

**Word。** 先读原文结构，再决定改哪一层；不要用空格、空行或手工加粗伪造标题层级。正式文件先确认是否适用 `GB/T 9704-2012`，一般报告不要冒充公文格式。已有文档默认输出新文件，不覆盖原稿；目录、页码、题注、交叉引用和跨页表头必须在最终文件中回读。详细步骤、模板规则和常见故障见 [word.md](references/word.md)。

**PPT。** 默认走 `oil-slide`，不在本工作流里另造模板。开工前跑 `scripts/check_ppt_env.py --json`；先问场合、受众、时长、页数、画幅和交付方式，宽泛需求先给大纲和 2–3 个真正不同的画风方向。涉及真实品牌、产品、公司、人物时先做品牌调研，封面必须带真实品牌资产。默认两段式：整套设计稿和 2×2 总览确认后，再还原 HTML；需要 PowerPoint 时才编译 `.pptx`。PPTX 必须跑 `verify_deck.py` 双端核验，`verification_ok` 为 false 不算完成。旧 `.pptx` 先拆解文字、表格、备注和嵌入图；复杂母版小修改用 `presentations`。详细交接与命令见 [ppt.md](references/ppt.md)；翻新、3:4/9:16/1:1 图文、故障和验收见 [ppt-cases.md](references/ppt-cases.md)。

**图表。** 先确定关系，再选图，再让代码生成，最后插入并回读。Word 图表以高分辨率 PNG 为主；PPT 不默认把统计图截成图片，优先在还原阶段用原生 HTML/CSS/SVG 或 PPTX 形状实现。规则、JSON 规格和插入命令见 [charts.md](references/charts.md)；本工作流自带 `scripts/render_chart.py` 和 `scripts/insert_chart.py`，复杂统计图可先用 `create-viz` 生成，再交给插入脚本。

## 学习材料与笔记

- 通用培训、教程或知识库文章：本工作流负责成文和文件生产，`learning-material-design` 负责教学结构、练习与反馈。
- 教学课件：`learning-material-design` 负责学习目标、例子、练习和反馈；`oil-slide` 负责幻灯片视觉、页面节奏和 PPTX 交付。
- 备考材料：`wf-study` 负责教材范围、页码、题目、错因和学习反馈；只有排版、图表或文件格式需要帮助时才转入本工作流，完成后返回原学习流程落账。
- 知识笔记：按 [笔记整理 SOP](references/note-organization.md) 先抽取来源和结论，再组织成 Markdown；写入思源、Kdocs 或 IMA 前先明确目标，写入后回读。
- 学习科学规则只在 `learning-material-design` 维护，本工作流不复制教学原理。

## 审查节奏

- 短文：初稿后一次，交付前一次。
- 超过 5 页的长文：大纲、样章、每章、最终各一次。
- 正式文件：内容、事实、格式、页码和附件分别检查，不把一次总审代替分项验收。
- PPT：大纲/画风方向、整套设计稿、HTML、PPTX 双端各一次；PPTX 未通过 `verification_ok` 不算完成。
- 图表：数据、选型、标签/单位、插入位置、渲染结果分别检查。
- 高风险文档：执行者自审后，再由独立审查者或用户复核；自报完成不等于主控验收。

每次审查只修当前切片和受影响范围，不借机重写无关章节。

## 进度与协作

简单任务只报“当前环节、状态、下一步”。复杂任务按 [playbook](references/playbook.md) 的进度格式报当前阶段、状态、本步目的、本步产物和下一步。只有用户明确点名 `wf-agent-team`、小队模式或子 Agent 时才进入组队规划；本流程不主动提议、不评估、不派遣。术语提示用 `vibehub`：先 `resolve --query "<术语>" --compact`，只采用返回的链接，每阶段最多 1–3 个；没有匹配不硬加。

## 技能边界

| 任务 | 主用能力 | 边界 |
| --- | --- | --- |
| Word 创建、编辑、渲染 | `documents` | DOCX 事实来源与渲染验收 |
| 中文正式公文 | `public-document-layout-master` | 只在正式公文场景启用 |
| 文档文风 | `oil-tone` | 不改事实、数字和引用 |
| 学习材料 | `learning-material-design` | 学习目标、练习与反馈；不替代 `wf-study` |
| PPT 创建、翻新、HTML/PPTX | `oil-slide` | PPT 主引擎；不做复杂母版小修 |
| 复杂母版/模板小修、Spaces | `presentations` | 只做模板绑定或少量编辑 |
| 已有逐页大纲、逐页迭代或离线放映 | `oil-ppt` | 点名、续做，或需要逐页状态管理与批量验收 |
| 数据图表 | `create-viz`、`data-visualization`、本地脚本 | Word 图 PNG；PPT 图原生 |
| PDF 交付 | `pdf` | 只在需要 PDF 时启用 |
| 视觉/界面/品牌 | `wf-design` | 不在本工作流重做 |
| 学科学习内容 | `wf-study` | 本工作流只做额外排版与验收 |
| 代码实现 | `wf-vibecode` | 不改产品代码 |

## 文件与 Git 边界

- 源材料、草稿和中间稿放项目的 `work/`；最终交付物放 `outputs/`。
- 一个共享文件只有一个写入负责人；多 Agent 并行时使用独立分支或工作区。
- 不覆盖原始 Word/PPT；输出文件名带版本或“修订”标识，变更说明与源文件放在一起。
- PPT 项目按 `oil-slide` 的目录约定放在 `work/<deck>/`（`assets/`、`prompts/`、`fragments/`、`web/`、`dist/`、`verify/`）；最终 `.pptx`、HTML、图片放 `outputs/`。
- 可复用的模板、脚本和 Markdown 源稿可以进 Git；大体积临时渲染图、缓存和导出的中间件不默认提交。
- 交付前核对当前文件实际内容、页面渲染和最终路径，不靠口头汇总。

## 资源导航

- 执行与内容：[playbook](references/playbook.md)、[content-design](references/content-design.md)。
- 笔记与学习：[笔记整理](references/note-organization.md)、[learning-materials](references/learning-materials.md)。
- 文件与图表：[word](references/word.md)、[ppt](references/ppt.md)、[PPT 翻新/图文/故障/验收](references/ppt-cases.md)、[charts](references/charts.md)。
- 验收：[acceptance](references/acceptance.md)。
- 经验：[habits](references/habits.md)。
- 依赖：[environment](references/environment.md)。
