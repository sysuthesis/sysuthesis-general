"""Test the actual release archives in isolated, offline XeLaTeX jobs."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import argparse
import hashlib
import json
import os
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
    parts = doc["outlines"][2:]
    require([len(p["kids"]) for p in parts] == [3, 3, 4, 3, 2, 7], "manual chapters")
    topics = [t for p in parts for c in p["kids"] for t in c["kids"]]
    require([t["destpageposfrom1"] for t in topics] == list(range(5, len(doc["pages"]) + 1)),
            "manual pagination or bookmark targets")
    require("开发环境" in parts[-1]["kids"][-1]["title"], "tools appendix")

    comparison = next(t for t in topics if t["title"] == "同一段正文，三种文献样式")
    page = str(comparison["destpageposfrom1"])
    text = subprocess.check_output(["pdftotext", "-layout", "-f", page, "-l", page, pdf, "-"]).decode()
    require(text.count("Sampling Techniques") == 3 and "COCHRAN W G." in text
            and "Cochran W G, 1977." in text and "Cochran W G. Sampling" in text
            and "(Cochran, 1977)" in text, "three rendered citation styles")

    def resolve(ref):
        return doc["qpdf"][1]["obj:" + ref]["value"] if isinstance(ref, str) else ref

    def links(page):
        annotations = resolve(resolve(page["object"])["/Annots"])
        return [resolve(a).get("/A", {}).get("/D") for a in annotations]

    targets = {target for page in doc["pages"][4:] for target in links(page)}
    require({"u:cite.0@cochran", "u:cite.0@lohr"} <= targets, "manual citation links")
    require(len({t for t in targets if t and t.startswith("u:cite.1@demo")}) == 20,
            "manual bibliography examples")
    require({"u:equation.1", "u:equation.2"} <= targets, "distinct equation references")
    toc = {target for page in doc["pages"][1:4] for target in links(page) if target}
    entries = sum(1 + len(p["kids"]) for p in parts)
    entries += sum(len(c["kids"]) for p in parts[:-1] for c in p["kids"])
    require(len(toc) == entries, "manual contents links")
    require(all("u:contents.0" in links(page) for page in doc["pages"][4:]), "return links")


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
                setup.write_text(setup.read_text().replace("style=gb7714-2025}", f"style={variant}}}"))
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
        workbook = output / "sysuthesis-workbook.pdf"
        subprocess.run(["qpdf", "--check", workbook], check=True)
        text = subprocess.check_output(["pdftotext", "-layout", workbook, "-"]).decode()
        require(all(word in text for word in ("决策树", "甘特图", "箱线图", "热力图", "Cochran")), "workbook")
        if channel == "online":
            legacy = compile_one(("bachelor", "guide"), "legacy-workbook")
            require(subprocess.check_output(["pdftotext", "-layout", legacy, "-"]).decode() == text,
                    "legacy guide mode differs from workbook")
        for marker in ("[J]", "[D]", "[C]", "[G]", "[R]", "[S]", "[P]", "[N]",
                       "[EB/OL]", "[DB/OL]", "[DS/OL]", "[CP/OL]", "[A]", "[CM]"):
            require(marker in text, f"workbook bibliography missing {marker}")
        pages = ["".join(page.split()) for page in text.split("\f")]
        for index, terms in enumerate([
            ("插图目录", "2-1分时座位利用率", "5-1甲室试测日"),
            ("表格目录", "2-1单日观测记录", "2-2每日早间观测记录"),
            ("符号说明表", "座位利用率", "无量纲"),
            ("缩略语表", "InterquartileRange", "四分位距"),
            ("研究设计", "观测单位"),
        ], 1):
            require(all(term in pages[index] for term in terms), f"workbook page {index+1}")
        require("上午与晚间对比" not in pages[1] and "上午与晚间对比" in pages[6],
                "short figure caption and full title")
        require("符号说明表" not in pages[2] and "缩略语表" not in pages[2],
                "front lists leaked into list of tables")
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
            require(("[1]" in text) == (style == "gb7714-2015"), style + " citation mode")
        print(channel, "OK: nine PDFs, workbook, mock scan, two alternative styles", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("channel", choices=["online", "ctan", "all"], default="all", nargs="?")
    parser.add_argument("--upstream", type=Path, default=ROOT / "sysuthesis.dtx")
    parser.add_argument("--jobs", type=int, default=2)
    args = parser.parse_args()
    for item in (["online", "ctan"] if args.channel == "all" else [args.channel]):
        test(item, args.upstream.resolve(), args.jobs)
