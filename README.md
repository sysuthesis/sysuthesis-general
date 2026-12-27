# SYSUThesis General · 中山大学本硕博论文模板（通用版）

一份正文，按学位和用途生成盲审、电子提交、双面印刷三种 PDF。由校友社区维护，未经学校认证。提交前请先看[规范对照与例外](docs/requirements.md)，再核对本学院当届通知。[MBA 模板](https://github.com/sysuthesis/mbathesis)单独维护，依据 2012 年的格式要求制作，未必符合现行规定，使用前请向学院确认。

[快速开始](#快速开始) · [写作指南](docs/guide.md) · [排版练习册](#排版练习册) · [提交前检查](#提交前检查) · [反馈与协作](#反馈与协作)

## 从哪里开始

| 目标 | 先打开 | 能看到什么 |
| --- | --- | --- |
| 开始写论文 | [正式版写作 ZIP](https://github.com/sysuthesis/thesis/releases/latest/download/sysuthesis-online.zip) | 导入在线编辑器，或解压后在本机编译 |
| 学习模板 | [使用手册](https://github.com/sysuthesis/thesis/releases/latest/download/sysuthesis-manual.pdf) | `sysuthesis-manual.pdf` 说明设置、排版功能、参数、故障排查与提交流程 |
| 练习排版 | [练习册源码](example/workbook.tex) · [下载与编译](#排版练习册) | `sysuthesis-workbook.pdf` 含 LaTeX 入门，以及图表、公式、代码与文献的源码和排印效果 |
| 比较不同版本 | [九份论文样例](https://github.com/sysuthesis/thesis/releases/latest) | 对照本硕博三种学位的封面、匿名处理和双面页序 |

### 不装软件，直接开始写作

1. 下载写作 ZIP，直接导入 Overleaf 或 TeXPage。选择 `main.tex` 为主文件、XeLaTeX 为编译器，先编译原样示例。
2. 在 `main.tex` 顶部选择学位和输出模式。例如，硕士电子版使用以下两行。

   ```tex
   \def\DegreeName{master}
   \def\OutputMode{electronic}
   ```

3. 在 `setup.tex` 填题名、专业和关键词，在 `content.tex` 和 `chapters/` 写正文，在 `references.bib` 整理文献。先改一段，确认 PDF 更新后再迁入全文。
4. 需要显示身份时，将 `identity.tex` 复制为 `private/identity.tex`，仅在私人项目中填写。送审前按[检查清单](#提交前检查)逐页复核。

**试用新版**　[Beta.5 写作 ZIP](https://github.com/sysuthesis/thesis/releases/download/v1.3.0-beta.5/sysuthesis-online.zip) · [配套手册](https://github.com/sysuthesis/thesis/releases/download/v1.3.0-beta.5/sysuthesis-manual.pdf) · [版本说明](https://github.com/sysuthesis/thesis/releases/tag/v1.3.0-beta.5)。该包内置三种文献样式。已发布版本的文件名、章节和功能以随包说明为准。

## 排版练习册

[下载 Beta.5 练习册 PDF](https://github.com/sysuthesis/thesis/releases/download/v1.3.0-beta.5/sysuthesis-workbook.pdf) · [下载正式版练习册](https://github.com/sysuthesis/thesis/releases/latest/download/guide.pdf) · [查看源码](example/workbook.tex)

从 Beta.4 起，练习册由 `guide.pdf` 更名为 `sysuthesis-workbook.pdf`。在当前源码根目录运行以下命令。

```sh
./build-docker workbook
```

打开 `build/sysuthesis-workbook.pdf`，对照 [example/workbook.tex](example/workbook.tex) 修改一张图或一条引用，再次编译比较结果。练习册单独生成，不会插入学位论文。旧命令 `./build-docker guide` 仍可用，并额外生成 `build/guide.pdf`。

在新版写作 ZIP 中，将 `main.tex` 的 `OutputMode` 改为 `workbook`，再编译 `main.tex`。此模式忽略学位，跳过个人信息。旧包使用 `guide`，新版也兼容该值。恢复写论文时改回 `blind`、`electronic` 或 `print`。

| 练习内容 | 源码位置 |
| --- | --- |
| LaTeX 基本语法、字体字号、标题与公式 | [第 1 章](example/chapters/basics.tex) |
| 三线表、跨页表、子图、证明、算法与 Python 代码 | [第 2 至 5 章](example/workbook.tex) |
| 折线图、饼图、流程图、决策树等 12 种图表 | [第 6 章](example/charts/gallery.tex) · [独立图表文件](example/charts/) |
| 20 条常用文献示例与文末条目 | [第 7 章](example/workbook.tex) · [文献库](example/references.bib) |

## 按任务查阅

| 我想做什么 | 阅读位置 |
| --- | --- |
| 填姓名、双导师、中英文摘要，拆分章节 | [封面和摘要](docs/guide.md#填写封面和摘要) · [分章与目录](docs/guide.md#分章与目录) |
| 插图、三线表、跨页续表、自动编号 | [插图和表格](docs/guide.md#插图和表格) · [公式与定理](docs/guide.md#公式与定理) |
| 排算法、贴代码、插入引用和脚注 | [算法与代码](docs/guide.md#算法与代码) · [文献与脚注](docs/guide.md#文献与脚注) |
| 准备附录、匿名稿、签名页与印刷稿 | [附录与致谢](docs/guide.md#附录与致谢) · [盲审与定稿](docs/guide.md#盲审与定稿) · [排错](docs/guide.md#排错) |

## 最新正式版与其他使用方式

| 使用环境 | 入口 | 操作 |
| --- | --- | --- |
| Overleaf | [从最新在线包导入](https://www.overleaf.com/docs?snip_uri=https%3A%2F%2Fgithub.com%2Fsysuthesis%2Fthesis%2Freleases%2Flatest%2Fdownload%2Fsysuthesis-online.zip) | 若远程导入失败，将下方 ZIP 手动上传为新项目 |
| TeXPage 或 Overleaf | [在线项目 ZIP](https://github.com/sysuthesis/thesis/releases/latest/download/sysuthesis-online.zip) | 导入 ZIP，主文件选 `main.tex`，编译器选 XeLaTeX |
| 本地 TeX Live / MacTeX | [内置模板文件的项目包](https://github.com/sysuthesis/thesis/releases/latest/download/sysuthesis-online.zip) | 完整解压后在主文件目录执行 `latexmk -xelatex -no-shell-escape main.tex`，打开 `main.pdf` |
| 手动管理依赖 | [CTAN 格式发行包](https://github.com/sysuthesis/thesis/releases/latest/download/sysuthesis-general.zip) | 依赖另装的 `sysuthesis` 文档类和文献样式。此包尚未提交 CTAN |
| 本地 Docker | [快速开始](#快速开始) | 使用 GitHub 仓库和原有命令，无需本机 TeX |
| 离线阅读 | [PDF 用户手册](https://github.com/sysuthesis/thesis/releases/latest/download/sysuthesis-manual.pdf) | 安装、写作、文献、签字页及 v1.1.0 迁移 |

下载写作 ZIP 后也可完整解压，在包含 `main.tex` 的目录执行 `sh build-docker.sh`，查看 `build/main.pdf`。[安装与排错](docs/distribution.md#本地安装)涵盖 Docker、MacTeX 和 TeX Live。

## 参考文献

使用 BibLaTeX 和 Biber。只改 `setup.tex` 中的 `style` 值，保留 `resource=references.bib`，然后重新编译。旧包缺少样式时可换用内置三种样式的 Beta.5 写作包。

| 样式值 | 用途 | 本例中的区别 |
| --- | --- | --- |
| `gb7714-2025` | 2025 数字顺序制，默认 | 上标编号，按首次引用顺序排列 |
| `gb7714-2015` | 学院要求 2015 版时使用 | 同样使用编号，示例中的英文姓氏为大写 |
| `gb7714-2025ay` | 2025 著者与出版年制 | 正文显示作者、年份，文末条目不编号 |

[手册第 6 章](packaging/manual/06-references.tex)对照同一段正文的三种排印效果。`demo` 开头的条目是虚构练习材料，正式写作时请替换为实际查阅的来源。参阅[文献与脚注](docs/guide.md#文献与脚注)。

## 示例内容

本科示例从校园自习室的分时计数出发，比较两间自习室在工作日和周末的利用率。硕士示例进一步讨论分层加权、复核阈值和敏感性分析。博士示例增加缺失观测的上下界证明与反例。附录提供 Python 复算代码，全部为模拟数据。

[十二种可编辑图表](docs/guide.md#十二种可编辑图表)包括折线图、饼图、分组柱状图、散点图、流程图、决策树、热力图、区间图、直方图、箱线图、误差棒图和甘特图。每张图都有[独立源码](example/charts)。

## 快速开始

安装并启动 Docker。首次运行需要联网拉取 [SYSUThesis TeX Live](https://github.com/sysuthesis/texlive)。在终端执行

```sh
git clone https://github.com/sysuthesis/thesis.git
cd thesis
./build-docker master blind
```

打开 `build/master-blind.pdf`。以下命令用于 Git 仓库根目录，在线包请按[写作 ZIP 说明](#最新正式版与其他使用方式)操作。

脚本从只读源码目录复制文件到临时目录，通过 XeLaTeX、Biber 和 latexmk 编译，容器内关闭网络与 shell escape。默认镜像为 `ghcr.io/sysuthesis/texlive:debian13`，可设置 `SYSU_TEX_IMAGE` 指向自行构建的同款镜像。编译失败时旧 PDF 可能仍在，请确认命令成功。

| 学位 | 盲审版 | 电子提交版 | 双面印刷版 |
| --- | --- | --- | --- |
| 本科 | `./build-docker bachelor blind` | `./build-docker bachelor electronic` | `./build-docker bachelor print` |
| 硕士 | `./build-docker master blind` | `./build-docker master electronic` | `./build-docker master print` |
| 博士 | `./build-docker doctor blind` | `./build-docker doctor electronic` | `./build-docker doctor print` |

只指定学位时编译该学位的三版。省略全部参数时生成九份 PDF。练习册需单独编译。九份论文的入口位于 [example](example)，文件名与输出同名。

## 项目文件

| 修改内容 | 仓库源码 | 写作 ZIP |
| --- | --- | --- |
| 选择学位和版本 | `./build-docker 学位 用途` | `main.tex` |
| 中英文题名、关键词和文献样式 | [example/setup.tex](example/setup.tex) | `setup.tex` |
| 摘要、图表目录、符号与缩略语表、章节顺序 | [example/content.tex](example/content.tex) | `content.tex` |
| 正文和图表 | [example/chapters/](example/chapters/) · [example/charts/](example/charts/) | `chapters/` · `charts/` |
| 文献库 | [example/references.bib](example/references.bib) | `references.bib` |
| 身份信息与签字扫描件 | `example/private/` | `private/` |
| 练习册 | [example/workbook.tex](example/workbook.tex) | `workbook-preamble.tex` 和 `workbook.tex` |

## 提交前检查

以下路径以仓库源码为例。使用写作 ZIP 时去掉 `example/` 前缀。

1. 每篇论文使用单独的工作目录。编辑 [setup.tex](example/setup.tex) 中的题名、专业与关键词。编辑 [content.tex](example/content.tex) 和 [references.bib](example/references.bib)，替换全部模拟数据。即使没有附录也保留 `\appendix`，上游文档类在这里插入参考文献。
2. 运行以下命令创建个人信息文件，然后修改姓名、院系、导师、编号、密级及日期。缺少该文件会使用示例身份。

```sh
mkdir -p example/private
cp -n example/identity.tex example/private/identity.tex
```

3. 盲审入口跳过个人信息文件、封面、扉页、声明、致谢及后记，并清空作者元数据。**请手工复核**正文、自引、图像、附件、专业、致谢性文字、项目编号、书签和文件名。若学院要求匿名封面或单独摘要，请按通知补充。
4. 本科电子版保留空白签名栏，连续排页。印刷版用 A4 长边翻转、实际大小，保留空白背页。校院统一印发封面时，先核对是否需要另印封面。
5. 研究生电子版默认与印刷版相同，签名栏留空。需要签字扫描件时，按印刷版前五页准备 A4 PDF，依次为封面、空白、已签扉页、空白、已签声明。放入 `example/private/master-front.pdf` 或 `example/private/doctor-front.pdf`，再编译对应电子版。仅检查页数，须自行核对签字、方向和清晰度。第六页自动留白，第七页开始摘要。学院另发的封底、承诺书和系统材料需另行准备。

`example/private/` 与生成的 PDF 已被 Git 忽略。正文和文献仍受版本控制，切勿将真实论文推送至公开仓库。

## 遇到问题

| 现象 | 先检查 |
| --- | --- |
| 在线编辑器选错文件或提示引擎错误 | 导入 `sysuthesis-online.zip`，主文件设为 `main.tex`，选择 XeLaTeX |
| 仍显示练习册 | 将 `OutputMode` 从 `workbook` 或 `guide` 切回论文模式 |
| 引用出现问号 | 检查引用键和 `references.bib`，确认 Biber 成功运行，再从头编译 |
| 改了源码，PDF 没变 | 确认命令成功，检查正在预览的文件名和输出路径 |

更多问题见[排错](docs/guide.md#排错)和[安装说明](docs/distribution.md)。

## 验证公开示例

使用干净检出，另需 Python 3、Poppler 和 qpdf。以下回归测试按仓库自带示例的内容和页数断言，不适用于改写后的个人论文。

```sh
./build-docker
python3 tests/check.py
./tests/front.sh
```

## 来源与许可

基于 Renier Tan 的 [irenier/sysuthesis](https://github.com/irenier/sysuthesis)，原样保留[本次采用的文档类源码](https://github.com/sysuthesis/sysuthesis-irenier/tree/33355eef48695353bb53d01e5909b542dabbcd54)及 [CTAN 说明](README-CTAN.md)。[2025 版文献样式](example/BIBLIOGRAPHY.md)由 Hu Zhenzhen 维护。本仓库新增入口、扩展宏包、示例和测试，采用 [LPPL 1.3c 或后续版本](LICENSE)。文档类上游维护者仍为原作者。样式配置使用该版本的模板实例，升级时需重跑测试。

## 手册源码

[手册入口](packaging/sysuthesis-manual.tex)分为快速开始、使用指南和参考三个部分，共 11 章、5 个附录。[各章源文件](packaging/manual/)可单独编辑。模板开发环境见[贡献指南](CONTRIBUTING.md#开发环境)。[本地重建与验证](docs/distribution.md#维护与验证)。

## 反馈与协作

[报告错误、核对规范或提建议](https://github.com/sysuthesis/thesis/issues/new/choose) · [查找已有问题](https://github.com/sysuthesis/thesis/issues) · [贡献指南](CONTRIBUTING.md)

请使用模拟数据复现问题，移除姓名、学号、签名和本机路径。涉及院系规范时请注明适用年份、学位和公开文件页码。

## 自动验证与发布

[GitHub Actions](https://github.com/sysuthesis/thesis/actions/workflows/thesis.yml) 在向 main 发起或更新 PR、推送分支或标签时编译九份示例，执行 PDF 检查和签字页替换测试。通过后可在运行页面下载 `thesis-pdfs`（九份论文）和 `typesetting-workbook`（排版练习册），另有 `distribution`（两个 ZIP 和 PDF 手册），保存 7 天。

只有向 `sysuthesis/thesis` 推送新标签才会发布。形如 `v1.3.0-beta.1` 的标签（支持 alpha、beta、rc 加序号）会标记为预发布，下载请从[版本列表](https://github.com/sysuthesis/thesis/releases)进入。主页和本文的 `releases/latest` 链接始终用于正式版。其他不符合规则的标签会被拒绝发布。

正式版使用 `v主版本.次版本.修订号`。例如，确认目标提交后执行以下命令（版本号仅作示例）。

```sh
git tag -a v1.2.1 -m 'SYSUThesis v1.2.1' HEAD
git push origin refs/tags/v1.2.1
```

发布任务直接使用本次验证通过的九份论文 PDF、练习册、手册及两份 ZIP，共 13 个附件。验证失败、标签已移动或删除时不会发布。工作流不覆盖已有 Release。请在推送前确认示例中没有私人论文或签字材料。
