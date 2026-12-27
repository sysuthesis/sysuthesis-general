# SYSUThesis General · 中山大学本硕博论文模板（通用版）

一份正文，按学位和用途生成盲审、电子提交、双面印刷三种 PDF。由校友社区维护，未经学校认证。提交前请先看[规范对照与例外](docs/requirements.md)，再核对本学院当届通知。[MBA 专用模板](https://github.com/sysuthesis/mbathesis)单独维护。

### 不装软件，直接开始写作

**[试用 Beta.2 内置项目包](https://github.com/sysuthesis/thesis/releases/download/v1.3.0-beta.2/sysuthesis-online.zip)** · [下载 64 页手册](https://github.com/sysuthesis/thesis/releases/download/v1.3.0-beta.2/sysuthesis-manual.pdf) · [查看预发布说明](https://github.com/sysuthesis/thesis/releases/tag/v1.3.0-beta.2)

1. 把这个 ZIP 直接导入 Overleaf 或 TeXPage，选 `main.tex` 和 XeLaTeX，先编译一次。
2. 在 `main.tex` 选择学位和用途，在 `setup.tex` 修改题名与关键词。
3. 院系要求 2015 版时，把 `style=gb7714-2025` 改成 `style=gb7714-2015`，重新编译。项目包也内置 2025 著者出版年制，无需另装文献样式。

已有 Docker 时也可解压后执行 `sh build-docker.sh`，打开 `build/main.pdf`。下方标注最新正式版的入口保留稳定版本，可能不包含预发布功能。

**[中文使用手册](docs/guide.md)** · [下载排版练习册 PDF](https://github.com/sysuthesis/thesis/releases/latest/download/guide.pdf) · [排版练习册源码](example/guide.tex) · [下载九份论文样例](https://github.com/sysuthesis/thesis/releases/latest)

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

在线项目包也可在本地写作，内含文档类、校徽样式和 2025 版文献样式。[安装与排错](docs/distribution.md#本地安装)涵盖 Docker、MacTeX 和 TeX Live。导入后修改 `main.tex` 顶部的 `DegreeName`（`bachelor`、`master`、`doctor`）和 `OutputMode`（`electronic`、`blind`、`print`、`guide`）。默认本科电子版。项目包按本地 XeLaTeX 环境验收，在线服务的字体与编译时间限制可能不同。详见[打包与验证说明](docs/distribution.md)。

**参考文献**　本硕博默认 GB/T 7714-2025 数字顺序制，统一采用 BibLaTeX 和 Biber。若学院指定 2015 版，请将 `setup.tex` 末行改为 `style=gb7714-2015`。另支持 `gb7714-2025ay` 著者—出版年制。旧版写作包缺少 2015 样式时请用上面的 Beta.2 包。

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

打开 `build/master-blind.pdf`。想先学习排版，可另运行 `./build-docker guide`，对照 `build/guide.pdf` 和练习册源码查看效果。

脚本从只读源码目录复制文件到临时目录，通过 XeLaTeX、Biber 和 latexmk 编译，容器内关闭网络与 shell escape。默认镜像为 `ghcr.io/sysuthesis/texlive:debian13`，可设置 `SYSU_TEX_IMAGE` 指向自行构建的同款镜像。编译失败时旧 PDF 可能仍在，请确认命令成功。

| 学位 | 盲审版 | 电子提交版 | 双面印刷版 |
| --- | --- | --- | --- |
| 本科 | `./build-docker bachelor blind` | `./build-docker bachelor electronic` | `./build-docker bachelor print` |
| 硕士 | `./build-docker master blind` | `./build-docker master electronic` | `./build-docker master print` |
| 博士 | `./build-docker doctor blind` | `./build-docker doctor electronic` | `./build-docker doctor print` |

只指定学位时编译该学位的三版。省略全部参数时生成九份 PDF。每个入口位于 [example](example)，文件名与输出同名。

## 开始写作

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

[手册入口](packaging/sysuthesis-manual.tex)按五篇十五章、七个附录组织。[各章源文件](packaging/manual/)可单独编辑。附录 G 按任务介绍写作、文献、绘图工具和模板开发环境。[本地重建与验证](docs/distribution.md#维护与验证)。

## 反馈与协作

[报告错误、核对规范或提建议](https://github.com/sysuthesis/thesis/issues/new/choose) · [查找已有问题](https://github.com/sysuthesis/thesis/issues) · [贡献指南](CONTRIBUTING.md)

请使用模拟数据复现问题，移除姓名、学号、签名和本机路径。涉及院系规范时请注明适用年份、学位和公开文件页码。

## 自动验证与发布

[GitHub Actions](https://github.com/sysuthesis/thesis/actions/workflows/thesis.yml) 在向 main 发起或更新 PR、推送分支或标签时编译九份示例，执行 PDF 检查和签字页替换测试。通过后可在运行页面下载 `thesis-pdfs`（九份论文）和 `typesetting-guide`（排版练习册），另有 `distribution`（两个 ZIP 和 PDF 手册），保存 7 天。

只有向 `sysuthesis/thesis` 推送新标签才会发布。形如 `v1.3.0-beta.1` 的标签（支持 alpha、beta、rc 加序号）会标记为预发布，下载请从[版本列表](https://github.com/sysuthesis/thesis/releases)进入。主页和本文的 `releases/latest` 链接始终用于正式版。其他不符合规则的标签会被拒绝发布。

正式版使用 `v主版本.次版本.修订号`。例如，确认目标提交后执行以下命令（版本号仅作示例）。

```sh
git tag -a v1.2.1 -m 'SYSUThesis v1.2.1' HEAD
git push origin refs/tags/v1.2.1
```

发布任务直接使用本次验证通过的九份论文 PDF、练习册、手册及两份 ZIP，共 13 个附件。验证失败、标签已移动或删除时不会发布。工作流不覆盖已有 Release。请在推送前确认示例中没有私人论文或签字材料。
