# 发行包与迁移

## 新手入口

将 [写作 ZIP](https://github.com/sysuthesis/sysuthesis-general/releases/latest/download/sysuthesis-online.zip) 整包导入 Overleaf 或 TeXPage，选择 XeLaTeX 编译 `main.tex`。选择文献格式只需在 `setup.tex` 修改 `style`，没有额外的样式安装步骤。本地安装一节仅供希望在自己电脑上编译的用户参考。

## 两种项目包

两者的根入口都是 `main.tex`。在线 ZIP 直接导入；CTAN 格式 ZIP 解压后进入 `sysuthesis-general/`。GitHub 的 Source code ZIP 是完整开发仓库，不适合直接导入在线编辑器。

- **在线包**随附从未修改的上游 dtx 提取的类和视觉样式、原始源码、许可与署名，以及 2015 顺序编码、2025 顺序编码和 2025 著者出版年样式。平台仍需提供 XeLaTeX、中文字体、Biber 和常用宏包。在线编译仅需项目文件和 TeX 环境，不需 Docker 或 shell escape。
- **CTAN 格式包**提供手写扩展 `sysuthesis-general.sty`、示例、双语说明、用户手册 PDF 和源码。依赖 [sysuthesis](https://ctan.org/pkg/sysuthesis) 1.1.0、对应的 sysuvisual 与 [GB/T 7714 文献样式](https://github.com/hushidong/biblatex-gb7714-2025)。缺少 2025 样式时，可从在线包中提取 `gb7714-2025` 和 `gb7714-2025ay` 的 bbx、cbx 文件安装到本地 TeX 树。扩展包尚未提交 CTAN。

## 本地安装

写论文优先使用 `sysuthesis-online.zip`，保留解压后的目录结构。里面已有 `sysuthesis.cls`、`sysuvisual.sty`、`sysuthesis-general.sty` 、2015 顺序编码和两种 2025 文献样式。XeLaTeX 和 Biber 由 Docker 镜像或本机 TeX 环境提供。以下方式任选一种。

### Docker

安装并启动 [Docker Desktop](https://docs.docker.com/get-docker/desktop) 或兼容的 Docker 服务。macOS、Linux 或已接入 Docker 的 Windows WSL 中，在解压后包含 `main.tex` 的目录执行以下命令。

```sh
docker version
sh build-docker.sh
```

首次运行需要联网拉取镜像，编译容器禁用网络。输出为 `build/main.pdf`。也可以在同一目录直接执行等价命令。

```sh
mkdir -p build
docker run --rm --network none --cap-drop ALL --security-opt no-new-privileges \
  --user "$(id -u):$(id -g)" -v "$PWD:/src:ro" -v "$PWD/build:/out" \
  ghcr.io/sysuthesis/texlive:debian13 sysu-build main.tex
```

### 原生 TeX

- macOS 下载完整版 [MacTeX.pkg](https://tug.org/mactex/mactex-download.html)，按安装器指引安装后重开终端。若尚找不到程序，请检查 `/Library/TeX/texbin` 是否在 PATH 中。
- Windows 从 [TeX Live 快速安装页](https://tug.org/texlive/quickinstall.html)下载并运行 `install-tl-windows.exe`，选择完整安装。Linux 按同页说明运行 `install-tl`，安装后将提示的二进制目录加入 PATH。

在解压后的项目目录执行 `latexmk -xelatex -no-shell-escape main.tex`，查看同目录的 `main.pdf`。若失败，依次运行 `xelatex --version`、`latexmk -v`、`biber --version`，确认工具可用。

### CTAN 格式包补装依赖

仅在使用当年官方 TeX Live 或 MacTeX 时用 tlmgr。Linux 系统包管理器安装的 TeX 由原包管理器维护。以下命令假定已有完整的中文排版环境。

```sh
tlmgr install sysuthesis biblatex biber latexmk biblatex-gb7714-2015
kpsewhich sysuthesis.cls
kpsewhich sysuvisual.sty
kpsewhich biblatex.sty
kpsewhich gb7714-2025.bbx
kpsewhich gb7714-2025.cbx
```

[sysuthesis](https://ctan.org/pkg/sysuthesis) 同时提供文档类与视觉样式，[biblatex-gb7714-2015](https://ctan.org/pkg/biblatex-gb7714-2015) 的新版也提供 2025 样式。已安装旧版时可在同一年度的软件源中执行 `tlmgr update sysuthesis biblatex biber biblatex-gb7714-2015`。每条 kpsewhich 命令都应返回路径。若要确认系统安装，请到空目录重新检查，避免误把项目内的文件当作系统依赖。

## 最小操作

编辑 `main.tex` 中两行，再用 XeLaTeX 编译。文献由 Biber 处理。示例为硕士盲审稿。

```tex
\def\DegreeName{master}
\def\OutputMode{blind}
```

- `DegreeName` 可取 `bachelor`、`master`、`doctor`。`OutputMode` 可取 `blind`、`electronic`、`print`、`workbook`。旧值 `guide` 仍可使用。练习册模式忽略学位。盲审和练习册均跳过个人身份文件。
- 上传时保留目录层次。若 Overleaf 的 URL 导入受限，请手工上传项目 ZIP。TeXPage 使用相同压缩包。首次编译后查看封面、中文字体、目录、文献、交叉引用与图表。平台若无法执行 Biber，请切换完整 TeX Live 环境或使用 Docker。
- 组件调用顺序见 [main.tex](../packaging/main.tex)。扩展在文档类之后加载，依赖主文件中的两个选择变量。自定义入口必须在加载文档类前同步设置匿名和单双面选项，仅设置输出变量不能保证盲审安全。
- 真实扫描件建议在本地合并。Git 忽略规则不适用于上传的在线 ZIP。

## 旧项目迁移

以下步骤适用于从 [sysuthesis/thesis](https://github.com/sysuthesis/thesis) 的 v1.x 版本迁移。现仓库的版本号从 v0.1.0 重新开始，内容接续 v1.3.0-beta.5。

1. 保留旧项目副本，先试编全新示例。已有 Docker 命令和九个入口继续可用。
2. 按字段迁移 `setup.tex` 中的题名、关键词、专业。版式和匿名逻辑已移入扩展，旧设置不要整份覆盖。迁移身份信息到私人目录。
3. 复制摘要、章节、图表和文献库。在线项目只复制 `\begin{document}` 与 `\end{document}` 之间的内容，额外宏包放在 `content-preamble.tex`。
4. 从 BibTeX 迁移到 BibLaTeX/Biber 时保留数据库扩展名，检查旧 `\citep` 等引用命令。本科默认 `gb7714-2015`，硕士和博士默认 `gb7714-2025`，学院另有要求时再切换。清除旧辅助文件，重查引文和参考文献。
5. 本地执行 `latexmk -xelatex -no-shell-escape main.tex`。若无法自动调用 Biber，先执行 `xelatex main.tex`、`biber main`，再运行两次 XeLaTeX。

## 维护与验证

主文件 `packaging/sysuthesis-manual.tex` 定义版式、目录与章节顺序，`packaging/manual/` 存放分章源码。新增文件时也要更新 `scripts/bundles.py` 的 `MANUAL_FILES` 白名单。CTAN 格式包包含可独立编译的手册源码与图表。写作 ZIP 只保留一个文档入口，避免在线编辑器误选手册。解压后在手册源文件旁运行 `latexmk -xelatex -no-shell-escape sysuthesis-manual.tex` 可重建手册。

需要 Python 3.10+、Git、Docker、qpdf 和 Poppler。以下命令从 HEAD 的白名单文件构建，工作目录中的未提交文件不会进入 ZIP。

```sh
python3 scripts/bundles.py
python3 scripts/check_bundles.py
```

产物位于 `build/`。`--ref` 可指定提交或 Git 树。测试从各自 ZIP 解压，在互相隔离的容器中验证九份示例、练习册、五页替换和两种备选样式。CTAN 测试将上游类和文献样式安装在单独的 TEXMFHOME。可用 `--upstream /path/to/sysuthesis.dtx` 提供从 CTAN 下载的同版本源码，脚本会检查固定摘要。

[Actions](../.github/workflows/thesis.yml) 只发布 GitHub Release。在线包和 CTAN 格式包本地可编译不代表平台已收录。两站实测与 CTAN 投稿分别跟踪，不自动提交。
