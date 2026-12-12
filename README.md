# wf-office

> 当前版本：`0.0.3`（2026-12-12）

![办公文档工作流：内容、图表、排版与渲染验收](assets/readme/hero.svg)

办公文档工作流，Word、PPT、Excel/CSV 与 PDF 四条主线。

它不是“Word 模板库”，而是一条可验收的流程：先确认读者和交付物，再组织内容、做图表、排版、渲染和校对。PPT 由 `oil-slide` 驱动，先出整套设计稿，确认后还原成可编辑 HTML，需要时导出原生 `.pptx`。已有文档默认输出副本，不覆盖原稿。

## 适合

- 写报告、汇报、会议纪要、方案、说明书、通知或正式文件。
- 修改已有 Word 的内容、结构或格式。
- 把散乱材料整理成一份能交付的文档。
- 把文章、对话或资料整理成能读、能查的知识笔记。
- 把讲义、培训材料、教程或知识库文章做成有学习效果的材料。
- 用代码生成图表并插入 Word。
- 给长文补目录、页码、题注、交叉引用和最终 PDF。
- 制作汇报、答辩、教学课件、发布会、技术分享或口播视频配套幻灯片。
- 翻新已有 PPT，或把品牌资料、旧 PPT 和真实截图重新设计成一套演示。
- 制作 3:4 小红书图文、9:16 竖屏或 1:1 方形图文卡片。
- 把演示交付成可编辑 HTML、原生 `.pptx` 或整套图片。
- 新建或修改 Excel/CSV 表格，做公式、图表、数据清洗和对账。
- PDF 合并、拆分、提取、压缩、表单、OCR 和格式转换。
- 批量套模板、批量导出 PDF/Word，或把 Office/PDF 转成 Markdown。

## 不适合

- 网页、App、界面或品牌设计：`wf-design`。
- 写代码、修功能：`wf-vibecode`。
- 学科学习计划、教材定位、题目讲解和错题记录：`wf-study`。
- 只整理 Git 或发布仓库：`wf-github-ops`。

## 常用路径

```text
新建报告：
文档契约 → 章节地图 → 一段样章 → 全文 → 图表/表格 → 渲染验收

修改已有 Word：
备份原文 → 只读诊断 → 确认改动范围 → 局部修改 → 页面差异 → 交付副本

只改格式：
保留内容与对象 → 套项目模板 → 检查标题/目录/页码 → 渲染

插入图表：
确定数据与关系 → 生成 PNG → 插入 Word → 检查题注、来源和渲染

Excel / CSV：
口径与表结构 → 样表 → 公式/图表 → 重算与回读

PDF 合并/拆分/OCR/转换：
样本页 → 批量处理 → 页数、文字层与版式回读

学习材料：
通用培训走本流程 + learning-material-design；
备考走 wf-study + learning-material-design，按需调用本流程做文件

新建 PPT：
PPT 契约 → 调研与大纲 → 2–3 个画风方向 → 整套设计稿 → 确认交付方式 → HTML/PPTX → 双端核验

翻新旧 PPT：
原稿备份 → extract_pptx 拆解 → 保留可用实图与事实 → 重新设计 → 核验

3:4 / 9:16 / 1:1 图文：
契约 → 大纲与设计稿 → 默认只要图片；需要改字再还原
```

## 关键文件

- `SKILL.md`：何时用、五个阶段、路径和边界。
- `references/playbook.md`：逐步执行手册。
- `references/content-design.md`：内容结构、信息呈现、图表与中文排版规则。
- `references/learning-materials.md`：学习材料入口；需要深做时读 `learning-material-design`。
- `references/note-organization.md`：知识笔记整理、云端写入与回读。
- `references/word.md`：Word 新建、修订、排版和验收。
- `references/ppt.md`：PPT 任务判断、契约、停点、HTML/PPTX 和交付；`references/ppt-cases.md`：翻新、图文、故障和验收。
- `references/charts.md`：图表选型、JSON 规格、代码生成和插入。
- `references/office-tasks.md`：Excel/CSV、PDF 日常操作、格式转换、批量模板和 OCR 的工具路由与安全规则。
- `references/acceptance.md`：交付前最小质量线。

## 图表命令

```bash
py -3 scripts/render_chart.py --spec chart.json --out chart.png --html chart.html
py -3 scripts/insert_chart.py --docx report.docx --image chart.png --output report-with-chart.docx --caption "图 1 各渠道收入" --alt "柱状图：各渠道收入及数据来源" --width-cm 16
```

## 依赖

核心依赖、插件和本机技能见 `references/environment.md`。Word 的最终渲染门禁由 `documents` 提供；Excel/CSV 以 `spreadsheets` 为主；PDF 以 `pdf` 为主；图表截图使用本机 Playwright。

PPT 需要 `oil-slide`（`npx skills add oil-oil/oil-slide`），以及 Python 3.10+、`Pillow`、`python-pptx`、Playwright + Chromium；使用随附生图脚本时还需要 Node.js 22+。PPTX 视觉核验优先 LibreOffice（`soffice`），没有时只能做结构检查并标注“视觉核验未完成”。开工前可运行 `py -3 scripts/check_ppt_env.py --json`，命令见 `references/ppt.md`，故障处理见 `references/ppt-cases.md`。

Excel/CSV 需要 `spreadsheets` 插件；PDF 日常操作需要 `pdf` 插件和 Poppler（`pdftoppm`）。批量模板、PDF 批处理和文档解析是可选能力：`docxtpl`、`pypdf`、`markitdown`、`ocrmypdf`，只在任务需要时安装。

跨机器没有 first-party 插件时，可用官方 `anthropics/skills`（约 20.5 万 star）的 `docx` / `xlsx` / `pdf` / `pptx` 作为兜底；本机已有 `documents`、`spreadsheets`、`pdf`、`oil-slide` 时不重复安装。

思源写入使用 `scripts/siyuan_note.py`；它需要本机思源运行，端口和访问码从思源配置或环境变量读取，脚本不会打印访问码。笔记结构检查使用 `scripts/note_check.py`。

## Oil 能力边界

Oil 的 CLI 是 `npx github:oil-oil/oil-cli`，用于发现、安装和更新 Oil 商店技能。本工作流使用的 Oil 能力是 `oil-slide`（PPT 主引擎）、`oil-tone`（文风）和 `vibehub`（术语提示），不把 Oil UI 误当办公文档能力。

`oil-slide` 的安装：

```bash
npx skills add oil-oil/oil-slide
```

## 安装与许可

```bash
npx skills add hayou2002/wf-office
npx skills add oil-oil/oil-slide
```

[MIT](LICENSE)

## 同系列

- [wf-design](https://github.com/hayou2002/wf-design)：网页、界面、交互与视觉设计
- [wf-study](https://github.com/hayou2002/wf-study)：学习与备考，按页取料
- [wf-wps-kb](https://github.com/hayou2002/wf-wps-kb)：WPS 个人知识库写入与读取
- [wf-maker](https://github.com/hayou2002/wf-maker)：把流程做成工作流 Skill
