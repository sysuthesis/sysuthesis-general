# SYSUThesis General · 中山大学本硕博论文模板（通用版）

本项目由校友社区独立维护。请根据本人院系当届通知检查版式、参考文献和匿名要求。本文档与配套扩展采用 LPPL 1.3c 或后续版本，文档类由 Renier Tan 维护。

## 直接在浏览器写作

将 sysuthesis-online.zip 整包导入 Overleaf 或 TeXPage，选 main.tex 和 XeLaTeX 后编译。本科默认使用 GB/T 7714-2015 顺序编码制，硕士和博士默认使用 2025 顺序编码制。院系另有要求时，打开 setup.tex，修改所用学位那一行的 `style` 值，重新编译即可。三种样式已经随项目提供。

## 选择编译环境

- 项目包（sysuthesis-online.zip）可在本地使用。已内置 sysuthesis.cls、sysuvisual.sty、2015 顺序编码及两种 2025 样式。解压后，在 main.tex 所在目录运行 `sh build-docker.sh`，打开 build/main.pdf。需先启动 Docker，首次下载镜像需联网。支持 macOS、Linux 和已接入 Docker 的 Windows WSL。
- 不用 Docker 时，安装完整版 [MacTeX](https://tug.org/mactex/mactex-download.html) 或 [TeX Live](https://tug.org/texlive/quickinstall.html)。重开终端，在 main.tex 所在目录运行 `latexmk -xelatex -no-shell-escape main.tex`，打开 main.pdf。
- CTAN 格式包（sysuthesis-general.zip）另需上游依赖。使用当年度官方 TeX Live 时可运行 `tlmgr install sysuthesis biblatex biber latexmk biblatex-gb7714-2015`。已装旧版时参阅手册附录 A。Linux 发行版管理的 TeX 请用系统包管理器维护。

## 开始使用

1. 在线项目包直接上传 ZIP，保留根目录 main.tex，选 XeLaTeX，开启自动文献编译。使用 CTAN 源码包时先安装上游 sysuthesis 1.1.0 及文献样式，进入 main.tex 所在目录执行 `latexmk -xelatex -no-shell-escape main.tex`。
2. 在 main.tex 顶部将 DegreeName 改为 bachelor（本科）、master（硕士）或 doctor（博士）。OutputMode 选 electronic（电子版）、blind（盲审）、print（印刷）或 workbook（练习册）。使用小写英文。练习册不读取身份文件，旧值 guide 仍可使用。
3. 在 setup.tex 修改题名、专业和关键词。将 identity.tex 复制为 private/identity.tex 再填写姓名、学号和导师。请勿把身份证明或签字扫描件传入公开项目。
4. 编辑 content.tex、chapters/ 和 references.bib。盲审前检查正文、图片、引文、附件、文件名和 PDF 属性。硕博电子版如需替换前五页，将五页 PDF 放在 private/master-front.pdf 或 private/doctor-front.pdf。上传云端前请核对隐私要求。
5. 更换文献样式或学位后建议清理缓存，再从头编译。详细说明见 https://github.com/sysuthesis/sysuthesis-general/blob/main/docs/guide.md 。

## 图表目录、符号与缩略语

在 `content.tex` 中找到 `\tableofcontents`，按需取消下方四行的注释，保留其后的 `\mainmatter`。练习册模式已启用全部四项。

- `\listoffigures` 与 `\listoftables` 根据带编号的图题、表题生成目录。长题名可用 `\caption[目录短名]{完整题名}`。
- `\input{chapters/symbols}` 与 `\input{chapters/abbreviations}` 分别读取符号和缩略语条目。请替换示例，核对单位和正文首次释义。
- 在 `setup.tex` 修改 `keywords` 与 `keywords*`，两组都用英文逗号分隔。检查中英文顺序、摘要末尾和 PDF 属性。

## 交稿前核对编译日志

搜索 `SYSUThesis:`。例如，硕士盲审应显示 `master / blind` 和 `identity skipped (anonymous)`。电子版或印刷版显示 `using sample identity.tex` 时仍在使用根目录示例，请核对 `private/identity.tex`。即使跳过身份文件，也要人工检查正文、图片和 PDF 属性。

看到 `Select XeLaTeX` 时修改编译器并清除缓存。看到 `Invalid DegreeName` 或 `Invalid OutputMode` 时，按提示修改主文件顶部相应字段。编译失败后，预览窗口或本地目录可能仍保留上一次的 PDF，请确认本次编译成功后再提交。

## 从旧仓库迁移

本模板原在 sysuthesis/thesis 仓库发布，最后一版为 v1.3.0-beta.5。现仓库的版本号从 v0.1.0 重新开始。

保留原工程备份，在新工程中迁移正文、图表、文献和个人配置。不要直接覆盖新的 setup.tex、sysuthesis-general.sty 或 main.tex。旧 content.tex 的文档环境、导言区不要复制到在线包的正文中。原仓库的 Docker 命令仍可使用。
