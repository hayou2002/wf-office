# wf-office 环境清单

> 由 wf-maker 生成，请勿手改；要改就改 `sources.json` 后重跑 `wf.py env`。

更新时间：2026-12-12

## 开工前自检

第一次用，先跑一次全量探测；以后不用每次扫，真正用到时再按需补：

- 首次使用：`py -3 scripts/check_deps.py --bootstrap`；缺的会提醒，确认后安装（要直接自动装加 `--yes`）。
- 后续使用：不主动全量检查；某个步骤真正用到某依赖却发现没有时，跑 `py -3 scripts/check_deps.py --need 依赖名`。
- 只有 wf-maker 时，把上面的 `check_deps.py` 换成 `wf.py deps <工作流>`。
- 分享给其他人前跑一次 `deps --portable`，确保没有「来源缺失」。

## 技能依赖

| 技能 | 版本 | 关系 | 来源 | 安装方式 | 用途 |
| --- | --- | --- | --- | --- | --- |
| create-viz | 93a4bd1e3f6d | 引用 | GitHub anthropics/knowledge-work-plugins › data/skills/create-viz | npx --yes skills add anthropics/knowledge-work-plugins --skill create-viz | 阶段 2、4：选择图表类型，用 Python/HTML 生成可复现的办公图表 |
| documents | — | 只写步骤 | 插件 documents | 安装插件 documents | 阶段 1-5：创建、编辑、批注、目录/页码、图片插入与 DOCX 渲染检查；随 App 提供 |
| kdocs | 2.9.0 | 引用 | GitHub kdocs-app/kdocs-skill | npx --yes skills add kdocs-app/kdocs-skill | 阶段 1、4：在线协作或 OTL 读写；仅在已确认平台、权限和版本时启用 |
| learning-material-design | 1.1.0 | 引用 | GitHub hayou2002/learning-material-design | npx --yes skills add hayou2002/learning-material-design | 阶段 2-4：学习材料的内容精加工、练习反馈与教学性呈现要求；文件验收留在本流程 |
| oil-ppt | — | 引用 | GitHub oil-oil/oil-ppt | npx --yes skills add oil-oil/oil-ppt --skill oil-ppt | 阶段 4：已有逐页大纲、逐页状态管理、批量验收或离线放映时使用 |
| oil-slide | 0.10.0 | 引用 | GitHub oil-oil/oil-slide › oil-slide | npx --yes skills add oil-oil/oil-slide --skill oil-slide | 阶段 2-4：PPT 调研、大纲与画风方向、整套设计稿、可编辑 HTML 与原生 PPTX 交付 |
| oil-tone | — | 引用 | GitHub oil-oil/oil-tone › skills/oil-tone | npx --yes skills add oil-oil/oil-tone --skill oil-tone | 阶段 1、4：文档内容写作、改写、润色与读者可读性检查 |
| pdf | — | 只写步骤 | 插件 pdf | 安装插件 pdf | 阶段 4-5：需要 PDF 交付或 PDF 版式检查时使用；随 App 提供 |
| presentations | — | 只写步骤 | 插件 presentations | 安装插件 presentations | 阶段 4：复杂母版、模板绑定、Spaces 或 Google Slides 等明确目标的少量编辑；仅在已安装插件时使用 |
| public-document-layout-master | 1.0.0 | 引用 | GitHub SeaWork-Labs/public-document-layout-master › skills/public-document-layout-master/payload | npx --yes skills add SeaWork-Labs/public-document-layout-master --skill public-document-layout-master | 阶段 2、4：中文正式公文/政务材料的 DOCX 排版与结构质检；仅在正式公文场景使用 |
| spreadsheets | — | 只写步骤 | 插件 spreadsheets | 安装插件 spreadsheets | 阶段 2、4：Excel/CSV 表结构、公式、图表、数据清洗与重算回读；随 App 提供 |
| vibehub | — | 引用 | GitHub oil-oil/vibe-hub-skill › skills/vibehub | npx --yes skills add oil-oil/vibe-hub-skill --skill vibehub | 阶段 1：把办公需求转成可验收的表达，并给必要术语一句人话；只采用解析器返回的链接 |

## 系统依赖

| 依赖 | 版本 | 用途 | 来源 | 安装 / 检查 |
| --- | --- | --- | --- | --- |
| LibreOffice | 24+ | PPTX 逐页渲染与 HTML/PPTX 双端视觉核验 | https://www.libreoffice.org/download/ | 安装：winget install --id TheDocumentFoundation.LibreOffice -e；检查：Test-Path "$env:ProgramFiles\LibreOffice\program\soffice.exe" |
| Python PPT 依赖 | Pillow 13+, python-pptx 1.0+, Playwright 1.56+ | Pillow、python-pptx、Playwright；图片处理、坐标量测、PPTX 编译与核验 | https://pypi.org/project/python-pptx/ | 安装：py -3 -m pip install pillow python-pptx playwright；检查：py -3 -c "import PIL, pptx, playwright; print('ok')" |
| Playwright Chromium | 1.56+ | HTML 幻灯片截图与浏览器核验 | https://playwright.dev/python/ | 安装：py -3 -m playwright install chromium；检查：py -3 -m playwright install --dry-run chromium |

## 自定义配置

第一次用到下面这些技能或工作流时,先问用户一次,再把结果记到对应位置;不改技能文件,不记密钥值。

- 暂无登记。需要用户本人配置时,用 `wf.py config <工作流> --needs "要定什么" --where "记在哪"`(工作流级)或 `wf.py link ... --config ...`(技能级)登记。

## 凭据与配置

本清单不记录任何密钥值。需要你自行准备的项目：

- 暂无登记；如果用到了需要密钥的步骤，用 `wf.py link <工作流> <技能> --credentials "需要什么、放在哪"` 补上。

## 恢复步骤

1. 先跑自检：`py -3 scripts/check_deps.py`（若存在）或 `wf.py deps <工作流>`。
2. 缺的按上表安装；可自动补装的用 `wf.py deps <工作流> --fix`，逐项确认后执行。
3. 用 `wf.py check <工作流>` 核对每个技能的版本是否和登记时一致。
4. 按「自定义配置」逐项确认；待配置的先问用户，不要替用户选。
5. 凭据按「凭据与配置」一节自行准备，不要写进本目录。
