# SYSUThesis General · 中山大学本硕博论文模板（通用版）

本项目由校友社区独立维护。请根据本人院系当届通知检查版式、参考文献和匿名要求。本文档与配套扩展采用 LPPL 1.3c 或后续版本，文档类由 Renier Tan 维护。

## 开始使用

1. 在线项目包直接上传 ZIP，保留根目录 main.tex，选 XeLaTeX，开启自动文献编译。使用 CTAN 源码包时先安装上游 sysuthesis 1.1.0 及文献样式，进入 main.tex 所在目录执行 `latexmk -xelatex -no-shell-escape main.tex`。
2. 在 main.tex 顶部将 DegreeName 改为 bachelor（本科）、master（硕士）或 doctor（博士）。OutputMode 选 electronic（电子版）、blind（盲审）、print（印刷）或 guide（练习册）。使用小写英文。选 guide 后不读取身份文件。
3. 在 setup.tex 修改题名、专业和关键词。将 identity.tex 复制为 private/identity.tex 再填写姓名、学号和导师。请勿把身份证明或签字扫描件传入公开项目。
4. 编辑 content.tex、chapters/ 和 references.bib。盲审前检查正文、图片、引文、附件、文件名和 PDF 属性。硕博电子版如需替换前五页，将五页 PDF 放在 private/master-front.pdf 或 private/doctor-front.pdf。上传云端前请核对隐私要求。
5. 更换文献样式或学位后建议清理缓存，再从头编译。详细说明见 https://github.com/sysuthesis/thesis/blob/main/docs/guide.md 。

## 从 v1.1.0 迁移

保留原工程备份，在新工程中迁移正文、图表、文献和个人配置。不要直接覆盖新的 setup.tex、sysuthesis-general.sty 或 main.tex。旧 content.tex 的文档环境、导言区不要复制到在线包的正文中。原仓库的 Docker 命令仍可使用。
