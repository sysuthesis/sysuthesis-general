# 发行包与迁移

## 两种项目包

两者的根入口都是 `main.tex`。在线 ZIP 直接导入；CTAN 格式 ZIP 解压后进入 `sysuthesis-general/`。GitHub 的 Source code ZIP 是完整开发仓库，不适合直接导入在线编辑器。

- **在线包**随附从未修改的上游 dtx 提取的类和视觉样式、原始源码、许可与署名，以及 2025 版数字顺序、著者—出版年样式。平台仍需提供 XeLaTeX、中文字体、Biber 和常用宏包。在线编译仅需项目文件和 TeX 环境，不需 Docker 或 shell escape。
- **CTAN 格式包**提供手写扩展 `sysuthesis-general.sty`、示例、双语说明、用户手册 PDF 和源码。依赖 [sysuthesis](https://ctan.org/pkg/sysuthesis) 1.1.0、对应的 sysuvisual 与 [GB/T 7714 文献样式](https://github.com/hushidong/biblatex-gb7714-2025)。缺少 2025 样式时，可从在线包中提取 `gb7714-2025` 和 `gb7714-2025ay` 的 bbx、cbx 文件安装到本地 TeX 树。扩展包尚未提交 CTAN。

## 最小操作

编辑 `main.tex` 中两行，再用 XeLaTeX 编译。文献由 Biber 处理。示例为硕士盲审稿。

```tex
\def\DegreeName{master}
\def\OutputMode{blind}
```

- `DegreeName` 可取 `bachelor`、`master`、`doctor`。`OutputMode` 可取 `blind`、`electronic`、`print`、`guide`。练习册模式忽略学位。盲审和练习册均跳过个人身份文件。
- 上传时保留目录层次。若 Overleaf 的 URL 导入受限，请手工上传项目 ZIP。TeXPage 使用相同压缩包。首次编译后查看封面、中文字体、目录、文献、交叉引用与图表。平台若无法执行 Biber，请切换完整 TeX Live 环境或使用 Docker。
- 组件调用顺序见 [main.tex](../packaging/main.tex)。扩展在文档类之后加载，依赖主文件中的两个选择变量。自定义入口必须在加载文档类前同步设置匿名和单双面选项，仅设置输出变量不能保证盲审安全。
- 真实扫描件建议在本地合并。Git 忽略规则不适用于上传的在线 ZIP。

## 旧项目迁移

1. 保留 v1.1.0 副本，先试编全新示例。已有 Docker 命令和九个入口继续可用。
2. 按字段迁移 `setup.tex` 中的题名、关键词、专业。版式和匿名逻辑已移入扩展，旧设置不要整份覆盖。迁移身份信息到私人目录。
3. 复制摘要、章节、图表和文献库。在线项目只复制 `\begin{document}` 与 `\end{document}` 之间的内容，额外宏包放在 `content-preamble.tex`。
4. 从 BibTeX 迁移到 BibLaTeX/Biber 时保留数据库扩展名，检查旧 `\citep` 等引用命令。默认 2025 数字顺序制。若学院指定 2015 版则切换为 `gb7714-2015`。清除旧辅助文件，重查引文和参考文献。
5. 本地执行 `latexmk -xelatex -no-shell-escape main.tex`。若无法自动调用 Biber，先执行 `xelatex main.tex`、`biber main`，再运行两次 XeLaTeX。

## 维护与验证

需要 Python 3.10+、Git、Docker、qpdf 和 Poppler。以下命令从 HEAD 的白名单文件构建，工作目录中的未提交文件不会进入 ZIP。

```sh
python3 scripts/bundles.py
python3 scripts/check_bundles.py
```

产物位于 `build/`。`--ref` 可指定提交或 Git 树。测试从各自 ZIP 解压，在互相隔离的容器中验证九份示例、练习册、五页替换和两种备选样式。CTAN 测试将上游类和文献样式安装在单独的 TEXMFHOME。可用 `--upstream /path/to/sysuthesis.dtx` 提供从 CTAN 下载的同版本源码，脚本会检查固定摘要。

[Actions](../.github/workflows/thesis.yml) 只发布 GitHub Release。在线包和 CTAN 格式包本地可编译不代表平台已收录。两站实测与 CTAN 投稿分别跟踪，不自动提交。
