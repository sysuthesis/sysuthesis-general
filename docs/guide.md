# SYSUThesis 论文写作与排版手册

第一次使用可先下载[Beta.4 内置项目包](https://github.com/sysuthesis/thesis/releases/download/v1.3.0-beta.4/sysuthesis-online.zip)和[完整手册 PDF](https://github.com/sysuthesis/thesis/releases/download/v1.3.0-beta.4/sysuthesis-manual.pdf)，直接用浏览器写作。已有正文时，按下面的任务查找。所有命令默认在仓库根目录运行，示例基于主分支。早期 v1.0.0 压缩包不含练习册，请使用[当前源码](https://github.com/sysuthesis/thesis/archive/refs/heads/main.zip)。

[LaTeX 入门](#latex-入门) · [项目文件结构](#项目文件结构) · [第一次编译](#第一次编译) · [跟做一次完整修改](#跟做一次完整修改) · [填写封面和摘要](#填写封面和摘要) · [常用版式速查](#常用版式速查) · [分章与目录](#分章与目录) · [插图和表格](#插图和表格) · [公式与定理](#公式与定理) · [算法与代码](#算法与代码) · [文献与脚注](#文献与脚注) · [附录与致谢](#附录与致谢) · [盲审与定稿](#盲审与定稿) · [排错](#排错)

## LaTeX 入门

先在空白项目中把下面的内容保存为 UTF-8 编码的 `main.tex`，选择 XeLaTeX 编译。已有论文的读者请另建练习目录，避免覆盖论文入口。

```tex
\documentclass[UTF8]{ctexart}
\usepackage{amsmath}
\begin{document}
\section{自习室观察}
今天开放了 80 个座位，其中 32 个有人使用。

上午的座位利用率为 40\%。
\end{document}
```

- `\documentclass` 选择文档类，方括号内是可选设置，花括号内是类名。导言区中的 `\usepackage` 用于加载宏包。
- 正文写在 `\begin{document}` 与 `\end{document}` 之间。空行分段，百分号后的内容是注释，显示百分号要写 `\%`。
- 在正文末尾加入下面的公式，重新编译直到引用变成编号。试着在它之前插入另一条编号公式，观察引用是否同步更新。

```tex
\begin{equation}\label{eq:occupancy}
  r_t = \frac{n_t}{N_t}\times 100\%, \quad N_t>0.
\end{equation}
按式~\eqref{eq:occupancy}，32 个座位占 80 个座位的 40\%。
```

## 项目文件结构

| 写作任务 | 解压后的项目包 | GitHub 仓库源码 |
| --- | --- | --- |
| 选择学位与用途 | `main.tex` | 例如 `example/master-blind.tex` |
| 题名、关键词和文献设置 | `setup.tex` | `example/setup.tex` |
| 个人信息 | 从 `identity.tex` 复制到 `private/identity.tex` | `example/private/identity.tex` |
| 添加宏包 | `content-preamble.tex` | `example/content.tex` 的导言区 |
| 摘要、正文、分章 | `content.tex`、`chapters/` | `example/content.tex`、`example/chapters/` |
| 图表与文献库 | `charts/`、`references.bib` | `example/charts/`、`example/references.bib` |
| 练习册 | `workbook-preamble.tex`、`workbook.tex` | `example/workbook.tex` |

练习写完后，只将正文片段移入模板，保留模板原有的文档类、文档环境和目录。项目中的 `.cls` 是文档类，`.sty` 是宏包，通常不需要修改。备份时保留源码、文献、样式、图片和定稿 PDF。`.aux`、`.toc`、`.bcf`、`.bbl` 是可重新生成的辅助文件，`.log` 是排错日志。

## 第一次编译

本地写作也可用内置文档类和文献样式的项目包。参阅[本地安装](distribution.md#本地安装)，选择 Docker 或完整 TeX 环境即可。

在线用户请下载[Beta.4 共用项目包](https://github.com/sysuthesis/thesis/releases/download/v1.3.0-beta.4/sysuthesis-online.zip)，在 Overleaf 或 TeXPage 导入 ZIP 并选择 XeLaTeX。项目包以 `main.tex` 为入口，本手册下文的 `example/` 路径在 ZIP 中对应根目录，导言区和正文分别放在 `content-preamble.tex` 和 `content.tex`。练习册对应 `workbook-preamble.tex` 与 `workbook.tex`。不要在这些文件中再添加文档起止命令。参阅[发行包与迁移](distribution.md)。


安装并启动 Docker，确认 `docker version` 同时显示客户端和服务端版本。macOS、Linux 用终端，Windows 可在已接通 Docker 的 WSL 中运行。下载 ZIP 并解压，或按下列命令克隆。已解压的用户从包含 `build-docker` 的目录运行最后两行即可。

```sh
git clone https://github.com/sysuthesis/thesis.git
cd thesis
./build-docker master electronic
./build-docker workbook
```

第一份成品是 `build/master-electronic.pdf`。第二份是 `build/sysuthesis-workbook.pdf`，可对照[排版练习册源码](../example/workbook.tex)学习。练习册省略封面和摘要，专门展示正文排版。无需把它整体插入论文。

旧命令 `./build-docker guide` 会同时写出新文件和 `build/guide.pdf`，方便已有脚本继续工作。在新版在线项目的 `main.tex` 中，`OutputMode` 可填 `workbook` 或旧值 `guide`。

| 练习册印刷页码 | 可复制的场景 | 额外宏包 |
| --- | --- | --- |
| I–VI | 目录、插图目录、表格目录、符号说明表和缩略语表 | 无 |
| 1–4 | LaTeX 入门：文档结构、段落、特殊字符、字体字号、标题与公式 | 无 |
| 5 | 脚注、列表、定义、带编号的多行公式、定理与证明 | 定理示例用 `keytheorems` |
| 6–8 | 并排子图、三线表、重复表头和续表、合并单元格 | `subcaption`、`longtable`、`multirow` |
| 9 | 算法伪代码、Python 源码 | `algorithm2e`、`listings` |
| 10 | 从计数到加权结果、并列公式和复算代码 | `listings` |
| 11–22 | 12 种统计图与示意图，附源码和练习 | `pgfplots`、TikZ |
| 23–32 | 20 条文献示例的源码、参考文献、附录和字段释义 | 无 |

**选择入口。** 第一个参数是 `bachelor`（本科）、`master`（硕士）或 `doctor`（博士），第二个是 `blind`、`electronic` 或 `print`。只写学位会依次生成三个版本。完全省略参数生成九份论文，练习册单独编译。第一次拉取镜像较慢，后续可复用本地镜像。

**日常写作。** 在 VS Code 打开整个文件夹，用内置终端执行命令，点击 `build/` 下相应 PDF 预览。若安装了 LaTeX Workshop，可用其 PDF 查看器。编译仍用本仓库脚本，单独编译 `content.tex` 缺少文档类。控制台最后应出现 `missing=0 unresolved=0` 和 `Written:`。失败时上一次的 PDF 仍可能存在。

## 跟做一次完整修改

这组练习使用虚构的自习室数据。先在项目副本中操作。每完成一步就编译一次，出现错误时只需检查最后一步。

### 第一步，增加一章

在项目包的 `chapters/pilot.tex` 中写入以下内容。使用仓库源码时，在 `example/chapters/` 下创建同名文件。

~~~tex
\chapter{试测设计}\label{ch:pilot}
\section{观测口径}
每次记录开放座位数和已占用座位数。临时停用的座位不计入分母。
观测前应明确抽样单位\cite{cochran}。
~~~

在正文 `content.tex` 的绪论之后、下一章之前加入 `\input{chapters/pilot}`。在讨论中用 `第~\ref{ch:pilot}~章` 回指。确认目录多出一章，点击编号能跳转到正确位置。示例文献库已包含 cochran，文末只应有一条相应的书目。

### 第二步，让公式、三线表与图共用一组数据

在刚写的章节中追加以下代码。先把图表所需的 `\input{charts/style}` 加到项目包的 `content-preamble.tex`，或仓库版 `example/content.tex` 的文档环境之前，只加载一次。

~~~tex
\begin{equation}\label{eq:pilot}
  r_t = \frac{n_t}{N_t}\times 100\%, \quad N_t>0.
\end{equation}
按式~\eqref{eq:pilot}计算表~\ref{tab:pilot}的利用率，
结果见图~\ref{fig:pilot}。
\begin{table}[htbp]
  \centering
  \caption{试测结果（模拟）}\label{tab:pilot}
  \begin{tabular}{lrrr}
    \toprule
    时点 & 开放座位 & 占用座位 & 利用率 \\
    \midrule
    09:00 & 80 & 32 & 40\% \\
    14:00 & 80 & 56 & 70\% \\
    19:00 & 80 & 72 & 90\% \\
    \bottomrule
  \end{tabular}
\end{table}
\begin{figure}[htbp]
  \centering\input{charts/line}
  \caption{三个时点的座位利用率（模拟）}\label{fig:pilot}
\end{figure}
~~~

### 第三步，修正一次观测

把表中 19 点的人数从 72 改成 68，利用率从 90% 改成 85%。在 `charts/line.tex` 中把最后的坐标从 `(19,90)` 改成 `(19,85)`。图表不会互相同步。晚间与早间相差 45 个百分点。搜索正文、中英文摘要和结论中沿用旧值的句子，逐一判断是否属于这组观测。练习册与论文共用绘图文件，若需保留原图，先复制该文件并修改引入路径。

### 第四步，交叉检查

| 检查对象 | 合格结果 | 若有异常 |
| --- | --- | --- |
| 目录与交叉引用 | 新章、公式、图、表均有正确编号 | 搜索重复的标签，重新运行 latexmk |
| 数据 | 表中 68 / 80 与图中 85% 一致 | 核对修改的是实际引用的文件 |
| 引文 | 同一文献沿用同一编号 | 检查引用键、Biber 日志与文献库路径 |
| 盲审 PDF | 姓名、签名、私人链接均已移除 | 同时检查图片、文件名、书签和 PDF 元数据 |

在本地安装 Poppler 后，可用以下命令辅助核对。在线项目下载的 PDF 请替换为实际文件名。图片中的文字仍需逐页查看。

~~~sh
pdftotext -layout build/master-blind.pdf - | less
pdfinfo build/master-blind.pdf
~~~

仍无法定位时，在[反馈入口](https://github.com/sysuthesis/thesis/issues/new/choose)附上用示例数据复现的步骤和首条错误，避免公开整篇论文与原始日志。

## 填写封面和摘要

| 文件 | 修改内容 | 盲审是否读取 |
| --- | --- | --- |
| [setup.tex](../example/setup.tex) | 只改开头的信息字段及按需增加宏包 | 是 |
| [identity.tex](../example/identity.tex) | 复制到 `example/private/identity.tex`，在副本里改个人信息 | 否 |
| [content.tex](../example/content.tex) | 双语摘要、目录、正文、附录、致谢 | 是，身份相关段落要加条件 |
| [references.bib](../example/references.bib) | 文献数据库 | 是，检查自引与作者信息 |

```sh
mkdir -p example/private
cp -n example/identity.tex example/private/identity.tex
```

保留已有副本。检查姓名中英文、院系、导师职称、学号和日期，日期格式为 `2026/06/01`。研究生填入密级和论文编号。学号保留前导零。双导师可写成 `supervisors = {第一导师~教授, 第二导师~副教授}`，英文也按相同次序填写。字段之间用英文逗号，姓名与职称间的 `~` 防止断行。

在 `setup.tex` 的现有 `\sysusetup[info]` 中替换对应字段，不要再复制一套文档入口。

```tex
title = {校园空间利用率与高峰时段分析},
title* = {Campus Space Use and Peak Hours},
major = {统计学}, major* = {Statistics},
keywords = {自习空间, 利用率, 分时观测},
keywords* = {study spaces, occupancy, time sampling}
```

标题过长先精简，必要时用 `\\` 指定换行，再检查封面、扉页、摘要页与 PDF 属性。修改中文和英文摘要时保留两个环境，关键词从配置自动读取。研究生摘要页会根据模式调整信息栏。

```tex
\begin{abstract}
说明研究问题、数据、方法、主要结果与适用范围。
\end{abstract}
\begin{abstract*}
State the question, method, main finding and limitations.
\end{abstract*}
```

本科中文摘要宜 300–500 字，硕士和博士一般分别不超过 1,200 和 2,000 字。具体来源、字体替代及学院例外见[规范核对表](requirements.md)。模板不会自动截断过长内容。

## 常用版式速查

[下载 v1.3.0-beta.4 使用手册](https://github.com/sysuthesis/thesis/releases/download/v1.3.0-beta.4/sysuthesis-manual.pdf)。主分支的[手册源码](../packaging/manual/)已重新编排，章节与该 PDF 不同。重编后的第 5 章说明图、表、公式与代码，第 6 章说明参考文献，第 9 至 11 章供查询参数、命令和格式数值。下表中的设置可先在副本中练习，正式论文请核对学院要求。

| 目的 | 示例 | 注意事项 |
| --- | --- | --- |
| 中文字体 | `{\songti 宋体}`、`{\heiti 黑体}`、`{\kaishu 楷体}`、`{\fangsong 仿宋}` | 花括号限制生效范围，字形取决于本机字体 |
| 字号 | `{\zihao{-4}小四}`、`{\zihao{5}五号}` | 负号表示“小”，段落内改变行距时在组内用 `\par` 结束 |
| 西文与代码 | `\emph{occupancy}`、`\texttt{seat\_count}` | 代码里的下划线需转义 |
| 章、节、小节 | `\chapter`、`\section`、`\subsection`、`\subsubsection` | 标题命令后紧跟 `\label{sec:sample}`，无需手写编号 |
| 目录与编号 | `\setcounter{tocdepth}{2}`、`\setcounter{secnumdepth}{3}` | 章为 0 级。在已有目录命令前设置，默认沿用模板即可 |
| 来源与页码 | `\cite{cochran}`、`\cite[23]{cochran}` | 23 是语法示例，实际页码要查原文 |
| 脚注与交叉引用 | `\footnote{仅统计开放座位。}`、`\ref{sec:sample}`、`\pageref{sec:sample}` | 脚注解释口径，后两项分别引用编号和页码 |
| 段落和列表 | `\noindent`、`{\centering 说明\par}`、`enumerate`、`itemize` | 正常分段空一行。数字列表与无序列表均用 `\item` |
| 分页 | `\newpage`、`\clearpage`、`\cleardoublepage` | 依次用于普通换页、排完浮动体再换页、双面排版时另起右页 |

### 小练习：在正文中引用带脚注的小节

将下列片段放在已有章节内。编译后，检查小节编号、脚注位置、文献表和页码跳转。替换文献库时把引用键换成自己的条目。

```tex
\section{样本选择}\label{sec:pilot-sample}
先界定抽样单位\cite{cochran}。
本次统计开放座位\footnote{检修中的座位不计入总数。}。

{\kaishu\zihao{5}说明：以下数据仅作排版练习。\par}
详见第~\pageref{sec:pilot-sample}~页的第~\ref{sec:pilot-sample}~节。
```

## 分章与目录

仓库示例按学位选取[多日观测](../example/chapters/fieldwork.tex)、[加权估计](../example/chapters/weights.tex)和[缺测边界](../example/chapters/bounds.tex)。更换选题时请同时替换摘要、分章文件、结论和附录复算代码。

短论文直接改 `content.tex`。长论文可创建 `example/chapters/`，将 `\mainmatter` 到 `\appendix` 之间的内容按章移到文件中，原位置改为

```tex
\mainmatter
\input{chapters/introduction}
\input{chapters/method}
\input{chapters/results}
\input{chapters/conclusion}
\appendix
```

例如 `example/chapters/method.tex` 可以这样开始。子文件不写 `\documentclass` 或 `\begin{document}`。

```tex
\chapter{研究方法}\label{ch:method}
\section{观测设计}\label{sec:design}
\subsection{样本选择}
我们在三个时点记录座位数。

第二段说明剔除条件。具体方法见第~\ref{sec:design}~节。
```

空一行分段，避免用多个 `\\` 垫空白。标题和编号由模板处理。`\chapter*` 不编号，也不会自动写入目录。需要图表目录时，在 `\tableofcontents` 后、`\mainmatter` 前加 `\listoffigures` 和 `\listoftables`。没有相应内容可不加。

### 可选前置页与关键词

通用模板的 `content.tex` 已预留以下四行，按院系要求取消相应注释。练习册默认全部开启。使用旧版时请连同扩展和章节文件一起更新。

```tex
\tableofcontents
\listoffigures
\listoftables
\input{chapters/symbols}
\input{chapters/abbreviations}
\mainmatter
```

图表目录会读取题名，长题名用 `\caption[目录短名]{正文完整题名}`。重新编译到页码稳定。编辑[符号说明表](../example/chapters/symbols.tex)和[缩略语表](../example/chapters/abbreviations.tex)中的三列条目，表头会在新页重复。它们不占用正文表号。四项沿用前置页页码并带有 PDF 书签。

`setup.tex` 中用 `keywords` 填中文、`keywords*` 填英文，均用英文逗号分隔，按同一顺序填写。普通短语整组换行。摘要环境会在结尾自动输出关键词，正文中不用重复输入。

**路径和引用。** 编译工作目录是 `example/`，即使在子文件里也从这里写相对路径。章节、图、表、公式、附录分别用 `ch:`、`fig:`、`tab:`、`eq:`、`app:` 前缀，每个标签全篇唯一。引用页码用 `\pageref{ch:method}`。

## 插图和表格

将图片放到 `example/figures/`。图表优先使用矢量 PDF，照片用 JPG，截图用 PNG。文件名建议用小写字母和连字符。PDF 默认被 Git 忽略，若需共享图源请单独确认其内容和版本管理方式。

```tex
如图~\ref{fig:peak} 所示，晚间座位需求较高。
\begin{figure}[htbp]
  \centering
  \includegraphics[width=.85\linewidth,height=.55\textheight,
                   keepaspectratio]{figures/peak.png}
  \caption{三个时点的座位利用率}\label{fig:peak}
\end{figure}
```

先准备 `peak.png`，也可用练习册的色条示例直接编译。`[htbp]` 允许图片在附近、页顶、页底或浮动页排列。图题放下方，表题放上方，`\label` 紧跟 `\caption`。并排图用两个宽度为 `.45\linewidth` 的 `subfigure`，中间放 `\hfill`。为每个子图和总图分别命名标签。

```tex
\begin{table}[htbp]
  \centering
  \caption{自习室观测结果}\label{tab:room}
  \begin{tabular}{lrr}
    \toprule
    时点 & 已占座位数 & 利用率 \\
    \midrule
    09:00 & 32 & 40\% \\
    19:00 & 72 & 90\% \\
    \bottomrule
  \end{tabular}
\end{table}
```

列格式 `lrr` 表示首列左对齐、后两列右对齐。长文本列可换成 `p{.45\linewidth}` 自动折行。跨页时在 `setup.tex` 增加 `\usepackage{longtable}`，按练习册复制整个 `longtable` 环境，直接放正文，外层不要套 `table`。`\endfirsthead` 前写首个表头，`\endhead` 前写续表标题和重复表头，`\endfoot` 前写转页提示，`\endlastfoot` 前写末页底线。只替换后面的数据行即可。

### 十二种可编辑图表

用当前源码运行 `./build-docker workbook`，打开练习册第 6 章。每幅图都是独立的矢量绘图源码，可在 [charts](../example/charts) 中直接修改。下表按正文印刷页码排列，PDF 阅读器中的物理页码需加 6。

| 页 | 场景与源码 | 如何替换数据 |
| --- | --- | --- |
| 11 | [折线图](../example/charts/line.tex) | 修改 `coordinates` 中的时刻和百分数，保持时间顺序，按需调整刻度 |
| 12 | [饼图](../example/charts/pie.tex) | 改顶部三类计数，扇区角度与占比自动计算。总数须为正，极小扇区需检查标签 |
| 13 | [分组柱状图](../example/charts/bars.tex) | 两个系列使用相同的类别顺序，纵轴从零开始 |
| 14 | [散点图](../example/charts/scatter.tex) | 每个点是一对观测。更新数据时同步调整重合标记和文字 |
| 15 | [流程图](../example/charts/flow.tex) | 修改节点文字、相对位置与箭头，条件出口注明是或否 |
| 16 | [决策树](../example/charts/tree.tex) | 按规则修改阈值和分支，核对边界值的走向 |
| 17 | [热力图](../example/charts/heatmap.tex) | 修改日期与百分比矩阵。缺失值单独处理，不计为零 |
| 18 | [区间图](../example/charts/interval.tex) | 每行填上下界，虚线标明决策阈值 |
| 19 | [直方图](../example/charts/histogram.tex) | 输入各组左边界与频数，最后补右边界坐标；频数之和等于样本数 |
| 20 | [箱线图](../example/charts/box.tex) | 输入须端、上下四分位数和中位数，离群点另填坐标 |
| 21 | [误差棒图](../example/charts/errorbars.tex) | 输入均值和误差幅度，注明标准差、标准误或置信区间 |
| 22 | [甘特图](../example/charts/gantt.tex) | 修改任务名、起止周及颜色，扩展工期时同步调整周数 |

在 `example/setup.tex` 开头增加 `\input{charts/style}`，然后将以下环境放进正文章节。若练习册也要编译，请把 `workbook.tex` 中相同的样式导入移除，避免重复定义。下面以折线图为例，其他图只需替换文件名、图题和标签。

```tex
egin{figure}[htbp]
  \centering
  \input{charts/line}
  \caption{试测日自习室利用率}\label{fig:pilot}
\end{figure}
见图~
ef{fig:pilot}。
```

图中的数值以教学案例为例。各图独立，修改一张图不会联动其他图或正文。改用自己的数据后，核对计量单位、图例、黑白打印效果及相邻图表的一致性。

## 公式与定理

行内用 `$N>0$`。多行共用一个编号时，将 `aligned` 放在 `equation` 中。每行都需编号时改用 `align`，不要再嵌套 `equation`。

```tex
\begin{equation}\label{eq:average}
  \begin{aligned}
    r_t &= n_t / N_t, \\
    \bar r &= \frac{1}{T}\sum_{t=1}^{T}r_t .
  \end{aligned}
\end{equation}
由式~\eqref{eq:average} 可得平均利用率。
```

`&` 标记对齐位置，`\eqref` 自动添加括号。文档类已加载 `amsmath`。需要定理时，在 `setup.tex` 加 `\usepackage{keytheorems}`，模板会定义 `definition`、`theorem`、`lemma` 等环境。不要同时加载 `thmtools`。

```tex
\begin{theorem}\label{thm:bound}
若每个利用率均在 $[0,1]$ 内，则其算术平均值也在该区间内。
\end{theorem}
\begin{proof}
对各项的上下界分别求和，再除以正的样本数即可。
\end{proof}
```

证明末尾靠右的 **□** 表示“证毕”（Q.E.D.）。这是 `proof` 环境自动添加的结束符，无需手动输入。

## 算法与代码

在 `setup.tex` 加 `\usepackage[ruled]{algorithm2e}` 和 `\usepackage{listings}`。伪代码在算法环境中用 `\;` 结束语句。程序片段直接放入 `lstlisting`，无需执行程序。

```tex
\begin{algorithm}[htbp]
  \caption{检查可用座位数}\label{alg:check}
  \KwIn{可用数 $N$}
  \If{$N\le0$}{\Return 无效\;}
  \Return 有效\;
\end{algorithm}

\begin{lstlisting}[language=Python,breaklines=true]
valid = total > 0
\end{lstlisting}
```

较长源码可放在 `example/code/rate.py`，用 `\lstinputlisting[language=Python]{code/rate.py}` 导入。Docker 关闭 shell escape，示例使用不依赖外部命令的排版方式。

## 文献与脚注

从 v1.2.0 起，`setup.tex` 默认使用 `backend=biblatex,resource=references.bib,style=gb7714-2025`。Beta.4 写作包已包含全部三种文献样式。若学院指定 GB/T 7714-2015，只改为 `style=gb7714-2015`；著者—出版年制使用 `style=gb7714-2025ay`。修改后清理旧辅助文件，重新编译。


在 `references.bib` 追加文献条目。现有 `cochran` 是书籍示例。下面是期刊条目的填写框架，使用前替换为核实过的真实信息。

```bibtex
@article{survey2026,
  author  = {作者甲 and 作者乙},
  title   = {文章标题},
  journal = {期刊全名},
  year    = {2026},
  volume  = {12},
  number  = {3},
  pages   = {21--36}
}
```

手册第 6 章比较三种文献样式，练习册第 7 章按类型列出 `.bib` 源码与文末结果。[示例库](../example/references.bib)里以 `demo` 开头的 20 条记录均为虚构练习材料。可在练习册试写 `\cite{demopaper,demoenglish}`，对照文末编号。正式写作请换成实际查阅的文献，避免用 `\nocite{*}` 把所有示例列入文献表。

- 一般引用用 `\cite{cochran}`，括号引用用 `\parencite{cochran}`，需要作者融入句子时用 `\textcite{cochran}`。同处多篇用 `\cite{cochran,survey2026}`，先添加第二个条目。
- BibTeX 作者之间用 `and`，英文姓名可按 `Family, Given` 填写。题名中要保留大小写的缩写用大括号保护，如 `{GIS}`。
- 补充解释用 `\footnote{这里说明调查口径。}`。脚注和文献引用用途不同。正文中的百分号、下划线、与号、井号分别写作 `\%`、`\_`、`\&`、`\#`。
- 本项目由 latexmk 自动调用 Biber，未引用的条目默认不列出。保留 `\appendix`，该命令触发参考文献输出。不要额外写一遍 `\bibliography`。

## 附录与致谢

`\appendix` 只写一次。之后每个 `\chapter` 自动按字母编号。正文用 `附录~\ref{app:survey}` 引用。没有附录时去掉附录章节，保留触发参考文献的命令。

```tex
\appendix
\chapter{调查问卷}\label{app:survey}
列出经匿名处理的问卷题目。
\chapter{补充分析}
列出稳健性检验。
```

让本科致谢、研究生后记保留在 `content.tex` 末尾已有的 `\ifBlind\else ... \fi` 内。含个人信息的成果清单可另存 `example/private/awards.tex`，仅在非盲审模式下读取。若学院要求匿名成果清单，另行制作符合要求的版本。

## 盲审与定稿

1. **送审前**运行 `./build-docker master blind`。从第一页检查摘要、目录、正文、参考文献与附录。搜中英文姓名、学号、单位、导师、项目号和邮箱，再查看页眉、PDF 属性、图中文字与文件名。模板无法识别正文中写入的身份信息。不要将源码目录交作盲审稿。
2. **印刷前**运行 `./build-docker master print`。A4、实际大小、长边翻转。先试打前八页，核对装订边、奇数页起章、页码及封面是否由学院提供。不要批量删除空白背页。
3. **本科电子稿**运行 `./build-docker bachelor electronic`。保留声明页，签名要求按学院当届通知执行。
4. **硕博电子稿**先编译对应印刷版。将 A4 封面、空白页、已签扉页、空白页、已签声明合成五页 PDF，命名为 `example/private/master-front.pdf` 或 `example/private/doctor-front.pdf`。再运行 `./build-docker master electronic` 或 `./build-docker doctor electronic`。逐页比对前五页，确认第六页空白，第七页开始中文摘要。未提供扫描件时会使用未签名的排版页。若院系要求其他页序、封底或承诺书，需另行准备。
5. **归档前**确认最终版可复制、未加密、字体已嵌入，核对题名与学校系统记录。安装 Poppler 后可用下列命令辅助检查。文字提取不能代替检查扫描图像。

```sh
pdfinfo build/master-electronic.pdf
pdffonts build/master-electronic.pdf
pdftotext -layout build/master-blind.pdf -
```

Git 忽略 `example/private/` 和 PDF，其他正文、图片、BibTeX 数据库可能被提交。建议在私人副本写作，公开仓库只保留模拟内容。打包 ZIP 时仍要手动排除私人文件。

## 排错

| 现象 | 先检查什么 |
| --- | --- |
| `Cannot connect to the Docker daemon` | 启动 Docker，检查 `docker version` 的服务端和当前上下文 |
| `Permission denied` | 确认在项目根目录；ZIP 解压后可用 `sh build-docker master blind` |
| 找不到 `sysuthesis.cls` | 用仓库脚本编译入口。脚本会在临时目录从 `sysuthesis.dtx` 提取类文件 |
| 提示缺少 `sysu-emblem.pdf` 或 `sysu-name-cn.pdf` | 上游类会加载 `sysuvisual` 作为后备。检查封面是否正确显示校徽或校名，再判断是否需要单独提供图片 |
| 图片找不到 | 核对相对 `example/` 的路径和文件名大小写，避免链接到工程外的文件 |
| `Missing character` | 查首个缺字提示，检查生僻字、特殊符号和字体，数学符号放入数学模式 |
| `??` 或 `undefined citation` | 检查标签唯一性、引用键大小写、BibTeX 逗号与括号，以及 `\appendix` 是否保留 |
| `Overfull` 或表格出界 | 缩短标题，调整图宽或改用定宽文本列，检查长网址与不可断开的字符串 |
| `Expected exactly five front pages` | 检查对应学位的前置 PDF 是否恰好五页，并核对空白页位置 |
| 修改后没有生效 | 核对入口、当前目录、输出时间和日志最后一行。失败后旧 PDF 仍可能存在 |
| 自己的论文未通过 `tests/check.py` | 该脚本仅回归测试仓库原始示例，固定了页数、标题和模拟数据。个人论文按学院要求验收 |

本手册参考了 [iRenier 示例](https://github.com/sysuthesis/sysuthesis-irenier/blob/33355eef48695353bb53d01e5909b542dabbcd54/test/sysuthesis-sample.tex)和 [DapengFeng 分章示例](https://github.com/sysuthesis/sysuthesis-dapengfeng/tree/aff88487a2b8a3e6df0434d805a973e8ea64e548/data)的场景组织。示例使用本仓库的命令与配置。
