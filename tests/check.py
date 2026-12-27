"""Regression checks for the unmodified public examples, using Poppler and qpdf."""
import json
import os
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
os.environ["LC_ALL"] = "C"


def run(*cmd):
    return subprocess.check_output(cmd, text=True, encoding="utf-8")


def compact(text):
    return "".join(text.split())


def check(degree, mode):
    pdf = ROOT / "build" / f"{degree}-{mode}.pdf"
    bachelor = degree == "bachelor"
    blind = mode == "blind"
    duplex = mode == "print" or (mode == "electronic" and not bachelor)

    def require(ok, detail):
        if not ok:
            raise ValueError(f"{pdf.name}: {detail}")

    run("qpdf", "--check", pdf)
    info = run("pdfinfo", pdf)
    require(re.search(r"Encrypted:\s+no", info), "encrypted")
    fonts = run("pdffonts", pdf).splitlines()[2:]
    require(fonts and all(f.split()[-5] == "yes" for f in fonts), "font embedding")
    raw = run("pdftotext", "-layout", pdf, "-").rstrip("\f").split("\f")
    pages = [compact(p) for p in raw]
    sizes = run("pdfinfo", "-f", "1", "-l", str(len(raw)), pdf)
    require(sizes.count("(A4)") == len(raw), "paper size")
    body = "".join(pages)
    require("??" not in body and "[1]COCHRAN" in body, "citation")
    require(len(pages) == (23 if duplex else 8 if blind else 12), "page count")
    if duplex:
        require(not any(pages[1::2]) and all(pages[::2]), "blank versos")
    else:
        require(all(pages), "unexpected empty page")
    content = pages[::2] if duplex else pages
    if blind:
        data = json.loads(run("qpdf", "--json", pdf))
        searchable = compact(body + info + json.dumps(data, ensure_ascii=False))
        for term in ("示例同学", "示例导师", "ExampleStudent", "Prof.Example",
                     "数学学院", "SchoolofMathematics", "学术诚信声明", "原创性声明",
                     "使用授权声明", "答辩委员会", "致谢", "后记", "感谢参与讨论"):
            require(term not in searchable, "blind leak: " + term)
        require("00000000" not in body and "Author:" not in info, "identity or author")
    else:
        cover, title, declaration = content[:3]
        kind = {"bachelor": "本科生毕业论文", "master": "硕士学位论文",
                "doctor": "博士学位论文"}[degree]
        require(kind in cover and "示例同学" in cover and "示例导师" in title, "cover")
        require("OccupancyofCampusStudySpaces" in title, "English title")
        if bachelor:
            require("00000000" in title and "学术诚信声明" in declaration, "integrity")
        else:
            require("答辩委员会" in title and "论文原创性声明" in declaration
                    and "使用授权声明" in declaration, "committee or statements")
        require(("致谢" if bachelor else "后记") in content[-1], "closing")
        content = content[3:]
    order = ["摘要", "abstract", "目录", "绪论", "结果与讨论", "结论", "参考文献", "附录A"]
    for page, label in zip(content, order):
        require(label.lower() in page.lower(), "section " + label)
    require("关键词" in content[0] and "Keywords" in content[1], "keyword placement")
    require(content[0].endswith("I") and content[2].endswith("V" if duplex else "III")
            and content[3].endswith("1"), "numbering")
    sep = "." if bachelor else "-"
    require(f"(1{sep}1)" in content[3] and f"表2{sep}1自习室" in content[4]
            and f"图2{sep}1各时点" in content[4], "chapter numbering")
    print(pdf.name, len(pages), "OK")
    return pages


for name in ("bachelor", "master", "doctor"):
    check(name, "blind")
    electronic = check(name, "electronic")
    printed = check(name, "print")
    if name != "bachelor" and electronic != printed:
        raise ValueError(f"{name}: electronic and print text differ")
