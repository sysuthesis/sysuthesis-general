# 参与 SYSUThesis General

## 先定位问题

在[已有 Issue](https://github.com/sysuthesis/sysuthesis-general/issues?q=is%3Aissue) 中搜索报错或关键词。能复现同一问题时，在原帖补充版本差异。新问题请[选择反馈类型](https://github.com/sysuthesis/sysuthesis-general/issues/new/choose)。

| 类型 | 有用的证据 |
| --- | --- |
| 错误报告 | 模板版本、学位和输出模式、引擎、最短复现步骤、首条错误 |
| 规范核对 | 通知年份、适用学院与学位、公开附件页码、对应样例页码 |
| 改进建议 | 一个写作场景、预期输出和判断是否解决的方法 |
| 使用求助 | 已读的章节、已试过的命令和具体卡点 |

公开反馈请从模拟数据开始。不要上传论文、签名、授权书、私人项目链接或完整日志。发现匿名信息泄漏时请用虚构身份重现，例如用“示例同学”说明哪个页眉仍显示姓名。

## 开发环境

需要 Git、Python 3.10 或更新版本、Docker、Poppler 和 qpdf。在仓库根目录先编译一个示例，再运行完整验证。

```sh
./build-docker master blind
./build-docker
python3 tests/check.py
./tests/front.sh
./build-docker workbook
```

检查脚本以公开示例的题名、页数、匿名字段和模拟数据为基准。不要在同一目录中放入自己的论文。

## 提交修改

1. Fork 仓库，从最新的 `main` 建立分支。一次 PR 解决一个问题。较大改动先开 Issue 核对范围。
2. 格式扩展放在 `example/sysuthesis-general.sty`，示例放在 `example/`。保留上游文档类和文献样式的来源与许可。不要直接修改打包生成的文件。
3. 按下表验证。提交前用 `git diff --cached` 检查暂存内容，保留私有文件在本机。向本仓库的 `main` 发起 PR，注明未覆盖的场景。使用可与 LPPL 1.3c 或后续版本兼容的材料并注明来源。

| 改动 | 建议验证 |
| --- | --- |
| Markdown | 预览页面，打开修改过的相对链接和锚点 |
| 单个示例或练习册 | `./build-docker master blind`（换成对应组合）或 `./build-docker workbook` |
| 通用版式、文献、隐私 | `./build-docker` 后运行 `python3 tests/check.py` 和 `./tests/front.sh` |
| 手册或打包 | 提交到本地分支后按[发行包验证步骤](docs/distribution.md)重建并验证两个 ZIP |

本地编译需要 Docker。PDF 回归检查另需 Python 3、Poppler 和 qpdf。PR 工作流验证合并后的示例、手册和两类发行包，不发布 Release。维护者审核时请核对影响范围、隐私、许可和测试结果，合并后关联或关闭对应 Issue。
