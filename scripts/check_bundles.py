"""Test the actual release archives in isolated, offline XeLaTeX jobs."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import tempfile
from zipfile import ZipFile

from bundles import ROOT, BUILD, FILES, MANUAL_FILES, PREVIEWS, STYLES, UPSTREAM_SHA256, docker

MODES = [(d, m) for d in ("bachelor", "master", "doctor")
         for m in ("blind", "electronic", "print")] + [("bachelor", "workbook")]


def require(ok, message):
    if not ok:
        raise ValueError(message)


def install(tree, source):
    """Install upstream in a separate TEXMF tree, never in the CTAN example."""
    require(hashlib.sha256(source.read_bytes()).hexdigest() == UPSTREAM_SHA256, "upstream hash")
    tex = tree / "tex/latex/sysuthesis"
    tex.mkdir(parents=True)
    for filename in STYLES:
        shutil.copyfile(ROOT / "example" / filename, tex / filename)
    docker("sh", "-ec", """
        cd /tmp
        cp /source/sysuthesis.dtx .
        xetex -interaction=nonstopmode -no-shell-escape -halt-on-error sysuthesis.dtx
        cp sysuthesis.cls sysuvisual.sty /texmf/tex/latex/sysuthesis/
        cd /
        for file in sysuthesis.cls sysuvisual.sty gb7714-2015.bbx gb7714-2015.cbx gb7714-2025.bbx gb7714-2025.cbx; do
            path=$(kpsewhich "$file")
            echo "$file -> $path"
            test "$path" = "/texmf/tex/latex/sysuthesis/$file"
        done
        grep 'GetIdInfo' /texmf/tex/latex/sysuthesis/sysuthesis.cls
    """, mounts=[(source, "/source/sysuthesis.dtx:ro"), (tree, "/texmf")],
        env=["TEXMFHOME=/texmf"])


def check_manual(pdf):
    subprocess.run(["qpdf", "--check", pdf], check=True)
    doc = json.loads(subprocess.check_output(["qpdf", "--json", pdf]))
    parts = doc["outlines"][3:]  # after the cover, quick reference and contents
    require([len(p["kids"]) for p in parts] == [2, 6, 3, 5], "manual chapters")
    chapters = [c for p in parts for c in p["kids"]]
    entries = [t for c in chapters for t in (c, *c["kids"])]
    targets = [t["destpageposfrom1"] for t in entries]
    first = targets[0]
    require(targets == sorted(targets) and targets[-1] <= len(doc["pages"]), "manual bookmark targets")
    starts = [c["destpageposfrom1"] for c in chapters]
    require(len(set(starts)) == len(starts), "manual chapters must start on separate pages")

    comparison = next(t for t in entries if t["title"].endswith("三种样式对比"))
    page = comparison["destpageposfrom1"]
    text = subprocess.check_output(["pdftotext", "-layout", "-f", str(page), "-l", str(page + 1),
                                    pdf, "-"]).decode()
    require("COCHRAN W G." in text and "Cochran W G, 1977." in text
            and "Cochran W G. Sampling" in text and "(Cochran, 1977)" in text,
            "three rendered citation styles")

    # Each source sample is followed by its typeset result.
    raw = subprocess.check_output(["pdftotext", "-layout", pdf, "-"]).decode().split("\f")
    pages = ["".join(page.split()) for page in raw]
    require("SYSUThesis" in pages[0], "manual wordmark text")
    ends = starts[1:] + [len(doc["pages"]) + 1]
    for title, terms in {
        "快速开始": ("本科生毕业论文（设计）", "硕士学位论文", "博士学位论文"),
        "前置部分": ("及资源配置优化研究", "OccupancyofCampusStudySpaces", "博士封面", "博士英文摘要",
                 "插图目录", "符号说明表"),
        "正文": ("第1章研究设计", "检修中的座位不计入总数", "续表2.1", "(b)两室的分布", "甘特图gantt.tex", "命题5.1", "算法1:"),
        "参考文献": ("[EB/OL]", "[DB/OL]", "[DS/OL]", "[CP/OL]", "[CM]"),
        "文后部分": ("(A1)", "(A-1)", "感谢导师的指导", "在学期间取得的科研成果"),
        "盲审、签字与提交": ("论文原创性声明",),
        "命令与环境": ("数据来自某高校图书馆", "数据来自中山大学图书馆"),
        "格式规范与模板实现": ("第1章研究设计", "中山大学硕士学位论文", "中山大学博士学位论文"),
    }.items():
        index = next(i for i, c in enumerate(chapters) if c["title"].endswith(title))
        text = "".join(pages[starts[index] - 1:ends[index] - 1])
        missing = [term for term in terms if term not in text]
        require("排印效果" in text and not missing, f"typeset results in {title}: {missing}")

    def resolve(ref):
        return doc["qpdf"][1]["obj:" + ref]["value"] if isinstance(ref, str) else ref

    def links(page):
        annotations = resolve(resolve(page["object"]).get("/Annots", []))
        return [resolve(a).get("/A", {}).get("/D") for a in annotations]

    body = {target for page in doc["pages"][first - 1:] for target in links(page) if target}
    require({"u:cite.0@cochran", "u:cite.0@lohr"} <= body, "manual citation links")
    # Every chapter and section, plus one entry for each part.
    toc_start = doc["outlines"][2]["destpageposfrom1"]
    toc = {target for page in doc["pages"][toc_start - 1:first - 1] for target in links(page) if target}
    toc.discard("u:contents.0")
    subsections = sum(len(c["kids"]) for c in chapters)
    require(len(toc) == len(parts) + len(chapters) + subsections, "manual contents links")
    require(all("u:contents.0" in links(page) for page in doc["pages"][first - 1:]), "return links")


def check_workbook(pdf):
    """Return the text after checking the lists, charts and reference examples."""
    subprocess.run(["qpdf", "--check", pdf], check=True)
    text = subprocess.check_output(["pdftotext", "-layout", pdf, "-"]).decode()
    pages = ["".join(page.split()) for page in text.split("\f")]

    def page_with(start):
        # Front lists have a running header and a heading, so the title occurs twice.
        found = [p for p in pages if p.startswith(start * 2)]
        require(len(found) == 1, f"workbook page {start}")
        return found[0]

    for start, terms in {
        "插图目录": ("3-1分时座位利用率", "6-1甲室试测日", "6-12八周观测研究"),
        "表格目录": ("3-1单日观测记录", "3-2每日早间观测记录", "3-3分时占用数"),
        "符号说明表": ("座位利用率", "无量纲"),
        "缩略语表": ("InterquartileRange", "四分位距"),
    }.items():
        page = page_with(start)
        require(all(term in page for term in terms), f"workbook {start}")
    require("上午与晚间对比" not in page_with("插图目录")
            and sum("上午与晚间对比" in page for page in pages) == 1, "short figure caption and full title")
    require("符号说明表" not in page_with("表格目录") and "缩略语表" not in page_with("表格目录"),
            "front lists leaked into list of tables")
    joined = "".join(pages)
    require("入门" in joined and "观测单位" in joined, "workbook chapters")
    for name in sorted(n for n in FILES if n.startswith("charts/")):
        if name not in ("charts/gallery.tex", "charts/style.tex"):
            require(f"绘图源码为{name}" in joined, f"workbook chart source {name}")
    # The source of all 20 entries is listed next to a citation of the entry.
    keys = re.findall(r"@\w+\{(demo\w+),", (ROOT / "example/workbook-references.bib").read_text())
    require(len(keys) == 20, "reference example count")
    for key in keys:
        require(re.search(r"@\w+\{" + key + ",", joined), f"workbook reference source {key}")
    for marker in ("[J]", "[D]", "[C]", "[G]", "[R]", "[S]", "[P]", "[N]",
                   "[EB/OL]", "[DB/OL]", "[DS/OL]", "[CP/OL]", "[A]", "[CM]"):
        require(marker in text, f"workbook bibliography missing {marker}")
    return text


def unpack(channel, dest):
    expected = set(FILES) | {"main.tex", "LICENSE", "README.md", "README-zh.md",
        "MANIFEST.txt", "content.tex", "content-preamble.tex", "workbook.tex",
        "workbook-preamble.tex"}
    if channel == "ctan":
        filename, prefix = "sysuthesis-general.zip", "sysuthesis-general/"
        expected.update(MANUAL_FILES)
        expected.update(PREVIEWS)
        expected.update(("sysuthesis-manual.pdf", "sysuthesis-manual.tex"))
    else:
        filename, prefix = "sysuthesis-online.zip", ""
        expected.update([*STYLES, "build-docker.sh", "BIBLIOGRAPHY.md", "sysuthesis.cls", "sysuvisual.sty",
                         "upstream/sysuthesis.dtx", "upstream/README-CTAN.md"])
    with ZipFile(BUILD / filename) as z:
        require(sorted(z.namelist()) == sorted(prefix + n for n in expected), "unexpected ZIP contents")
        require(z.read(prefix + "MANIFEST.txt").decode().splitlines() == sorted(expected), "manifest")
        z.extractall(dest)
    project = dest / prefix
    if channel == "ctan":
        check_manual(project / "sysuthesis-manual.pdf")
        require((project / "sysuthesis-manual.pdf").read_bytes() ==
                (BUILD / "sysuthesis-manual.pdf").read_bytes(), "manual mismatch")
    else:
        for style in STYLES:
            require((project / style).read_bytes() == (ROOT / "example" / style).read_bytes(),
                    "bundled bibliography style mismatch")
        docker("sh", "-ec", 'cd /work; for f in "$@"; do test "$(kpsewhich "$f")" = "./$f"; done',
               "sh", *STYLES, mounts=[(project, "/work:ro")])
        subprocess.run(["sh", "-n", project / "build-docker.sh"], check=True)
        entries = [p.name for p in project.rglob("*.tex") if r"\documentclass" in p.read_text()]
        require(entries == ["main.tex"], "ambiguous online main")
    return project


def check_entry(project):
    """Invalid settings must stop before the class or any private files load."""
    docker("sh", "-ec", r"""
        cd /tmp
        reject() {
            if "$1" -interaction=nonstopmode -jobname="$2" "$3" > "$2.txt"; then
                echo "Unexpected success: $2" >&2
                exit 1
            fi
            grep -F "$4" "$2.txt"
            test ! -f "$2.pdf"
        }
        reject pdflatex pdftex main.tex "Select XeLaTeX for main.tex"
        reject lualatex luatex main.tex "Select XeLaTeX for main.tex"
        sed 's/DegreeName{bachelor}/DegreeName{masters}/' main.tex > degree.tex
        sed 's/OutputMode{electronic}/OutputMode{blnid}/' main.tex > mode.tex
        reject xelatex degree degree.tex "Invalid DegreeName"
        reject xelatex mode mode.tex "Invalid OutputMode"
    """, mounts=[(project / "main.tex", "/tmp/main.tex:ro")])


def long_fields(project):
    # Only edit a temporary copy of the distribution. Exercise the private override too.
    with (project / "setup.tex").open("a") as f:
        f.write(r"""
\sysusetup[info]{
  title={基于多源时空数据与分层抽样方法的高校自习空间利用效率及资源配置优化研究},
  title*={Evaluating University Study Space Use and Optimizing Resource Allocation
          with Multisource Spatiotemporal Data and Stratified Sampling},
  major={管理科学与工程（信息管理与信息系统方向）},
  major*={Management Science and Engineering (Information Management and Information Systems)}
}
""")
    private = project / "private"
    private.mkdir()
    (private / "identity.tex").write_text((project / "identity.tex").read_text() + r"""
\sysusetup[info]{
  department={数据科学与计算机科学技术学院},
  supervisors={张示例~教授, 李示例~副教授, 陈示例~研究员},
  supervisors*={Prof.~Alexandra Example, Assoc.~Prof.~Morgan Example, Dr.~Christopher Example}
}
""")


def own_thesis(project):
    """Follow the manual: remove the example files and start from its skeleton."""
    source = (ROOT / "packaging/manual/03-project.tex").read_text()
    section = source.split(r"\label{sec:replace}", 1)[1]
    skeleton = section.split(r"\begin{latexblock}", 1)[1].split(r"\end{latexblock}", 1)[0]
    shutil.rmtree(project / "chapters")
    shutil.rmtree(project / "charts")
    for name in ("workbook.tex", "workbook-preamble.tex", "workbook-references.bib"):
        (project / name).unlink()
    (project / "chapters").mkdir()
    for name in re.findall(r"\\input\{(chapters/\w+)\}", skeleton):
        (project / (name + ".tex")).write_text("\\chapter{新章}\n正文\\cite{mybook}。\n")
    (project / "references.bib").write_text(
        "@book{mybook, author={甲}, title={书名}, publisher={出版社}, location={广州}, year={2026}}\n")
    (project / "content.tex").write_text(skeleton)


def check_long_fields(pdf, degree, reference):
    def pages(path):
        return subprocess.check_output(["pdftotext", "-layout", path, "-"]).decode().rstrip("\f").split("\f")

    output = pages(pdf)
    require(len(output) == len(pages(reference)), f"{degree}: front matter shifted")
    for i in (0, 1 if degree == "bachelor" else 2):
        lines = ["".join(line.split()) for line in output[i].splitlines()]
        require("资源配置优化研究" in "".join(lines), f"{degree}: title clipped")
        for name in ("张示例教授", "李示例副教授", "陈示例研究员"):
            require(any(name in line and line.count("示例") == 1 for line in lines),
                    f"{degree}: supervisors overlap or missing on page {i+1}")
    if degree != "bachelor":
        abstract = "".join(output[8].split())
        for term in ("InformationSystems", "AlexandraExample", "MorganExample", "ChristopherExample"):
            require(term in abstract, f"{degree}: cropped English abstract field {term}")


def test(channel, source, jobs):
    with tempfile.TemporaryDirectory(dir=BUILD) as tmp:
        work = Path(tmp)
        project = unpack(channel, work / "source")
        check_entry(project)
        output = work / "pdf"
        output.mkdir()
        mounts, env = [], []
        if channel == "ctan":
            install(work / "texmf", source)
            mounts = [(work / "texmf", "/texmf:ro")]
            env = ["TEXMFHOME=/texmf"]

        def compile_one(choice, variant="", front=None):
            degree, mode = choice
            name = variant or ("sysuthesis-workbook" if mode == "workbook" else f"{degree}-{mode}")
            copy = work / name
            shutil.copytree(project, copy)
            main = copy / "main.tex"
            text = main.read_text()
            for key, old, new in [("DegreeName", "bachelor", degree), ("OutputMode", "electronic", mode)]:
                before = r"\def" + chr(92) + key + "{" + old + "}"
                require(text.count(before) == 1, f"missing {key}")
                text = text.replace(before, before.replace(old, new))
            main.write_text(text)
            if variant and variant.startswith("gb"):
                setup = copy / "setup.tex"
                text = setup.read_text()
                require(text.count("style=gb7714-2025}") == 1, "graduate style setting")
                setup.write_text(text.replace("style=gb7714-2025}", f"style={variant}}}"))
            if mode in ("workbook", "guide"):
                # The workbook must not depend on the reader's own bibliography.
                (copy / "references.bib").write_text("% my own references\n")
            if variant == "own-thesis":
                own_thesis(copy)
            if variant.startswith("long-"):
                long_fields(copy)
            if variant == "lists":
                body = copy / "content.tex"
                content = body.read_text()
                for command in (r"\listoffigures", r"\listoftables", r"\input{chapters/symbols}",
                                r"\input{chapters/abbreviations}"):
                    require("%" + command in content, command)
                    content = content.replace("%" + command, command)
                body.write_text(content)
                with (copy / "setup.tex").open("a") as f:
                    f.write(r"""
\sysusetup[info]{
  keywords={校园自习空间, 座位利用率, 多时点抽样调查, 教学资源配置, 供需差异分析, 空间规划},
  keywords*={campus study spaces, seat occupancy, time sampling,
             resource allocation, supply and demand, space planning}
}
""")
            if front:
                (copy / "private").mkdir()
                shutil.copyfile(front, copy / "private/master-front.pdf")
            if mode in ("blind", "workbook", "guide"):
                (copy / "private").mkdir()
                (copy / "private/identity.tex").write_text(r"\errmessage{Unexpected private input}")
            docker("sysu-build", "main.tex", "--output", name + ".pdf",
                   mounts=[(copy, "/src:ro"), (output, "/out"), *mounts], env=env)
            return output / (name + ".pdf")

        with ThreadPoolExecutor(max_workers=jobs) as pool:
            list(pool.map(compile_one, MODES))
        subprocess.run(["python3", ROOT / "tests/check.py"], check=True,
                       env={**os.environ, "SYSU_PDF_DIR": str(output)})
        if channel == "online":
            for degree in ("bachelor", "master", "doctor"):
                sample = compile_one((degree, "electronic"), "long-" + degree)
                check_long_fields(sample, degree, output / f"{degree}-electronic.pdf")
        lists = compile_one(("master", "blind"), "lists")
        pages = subprocess.check_output(["pdftotext", "-layout", lists, "-"]).decode().split("\f")
        for i, term in enumerate(("供需差异分析，空间规划", "supplyanddemand,spaceplanning", "目录",
                                  "插图目录", "表格目录", "符号说明表", "缩略语表", "绪论")):
            require(term in "".join(pages[i].split()), f"lists: {term}")
        require("space planning" in pages[1] and "示例同学" not in "".join(pages),
                "English phrase split or identity leak")
        own = compile_one(("master", "electronic"), "own-thesis")
        text = subprocess.check_output(["pdftotext", own, "-"]).decode()
        require("书名" in text and "致谢内容" in text and "??" not in text and "自习室" not in text.split("目录", 1)[1],
                "thesis built from the manual's skeleton")
        text = check_workbook(output / "sysuthesis-workbook.pdf")
        if channel == "online":
            legacy = compile_one(("bachelor", "guide"), "legacy-workbook")
            require(subprocess.check_output(["pdftotext", "-layout", legacy, "-"]).decode() == text,
                    "legacy guide mode differs from workbook")
        front = work / "front.pdf"
        subprocess.run(["qpdf", output / "master-print.pdf", "--pages", ".", "3,2,1,4,5",
                        "--", front], check=True)
        signed = compile_one(("master", "electronic"), "with-scan", front)
        first = subprocess.check_output(["pdftotext", "-l", "1", signed, "-"]).decode()
        require("答辩委员会" in "".join(first.split()), "front replacement")
        for style in ("gb7714-2015", "gb7714-2025ay"):
            result = compile_one(("master", "blind"), style)
            text = "".join(subprocess.check_output(["pdftotext", result, "-"]).decode().split())
            require("cochran" in text.lower() and "1977" in text and "??" not in text, style)
            require(("[1]COCHRAN" in text) == (style == "gb7714-2015"), style + " citation mode")
        print(channel, "OK: nine PDFs, workbook, mock scan, own thesis, two alternative styles", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("channel", choices=["online", "ctan", "all"], default="all", nargs="?")
    parser.add_argument("--upstream", type=Path, default=ROOT / "sysuthesis.dtx")
    parser.add_argument("--jobs", type=int, default=2)
    args = parser.parse_args()
    for item in (["online", "ctan"] if args.channel == "all" else [args.channel]):
        test(item, args.upstream.resolve(), args.jobs)
