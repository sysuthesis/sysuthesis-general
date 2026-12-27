#!/usr/bin/env python3
"""Build reproducible file lists from a Git tree. Never walk a user's project."""
import argparse
import hashlib
import os
from pathlib import Path
import subprocess
import tempfile
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
BUILD = ROOT / "build"
IMAGE = os.getenv("SYSU_TEX_IMAGE", "ghcr.io/sysuthesis/texlive:debian13")
UPSTREAM_SHA256 = "676ab54766531a6573374443d4614700af32df23ab40f928f7e445a379c2b9d1"
VERSIONS = ("2015", "2025", "2025ay")
# Sample pages typeset by the thesis class itself: name, degree, mode, variant.
PAGES = [("bachelor", "bachelor", "electronic", ""), ("master", "master", "electronic", ""),
         ("doctor", "doctor", "electronic", ""),
         ("blind", "master", "blind", ""), ("title", "bachelor", "electronic", "title")]
PREVIEWS = [f"manual/citation-{style}.pdf" for style in VERSIONS]
PREVIEWS += [f"manual/page-{page[0]}.pdf" for page in PAGES]
STYLES = [f"gb7714-{style}.{ext}" for style in VERSIONS
          for ext in ("bbx", "cbx")]
MANUAL_FILES = [f"manual/{name}.tex" for name in """
    citation-sample page-sample-preamble page-sample cover quickref 01-overview 02-quickstart 03-project 04-front 05-body
    06-references 07-back 08-submission 09-parameters 10-commands 11-requirements
    A-installation B-editors C-troubleshooting D-migration E-community
""".split()]
CHARTS = "bars box errorbars flow gallery gantt heatmap histogram interval line pie scatter style tree"
FILES = ["front-lists.tex", "sysuthesis-general.sty", "setup.tex", "identity.tex", "references.bib",
         "workbook-references.bib"]
FILES += [f"chapters/{s}.tex" for s in ("basics", "bounds", "fieldwork", "weights", "symbols", "abbreviations")]
FILES += [f"charts/{s}.tex" for s in CHARTS.split()]


def docker(*args, mounts, env=()):
    cmd = ["docker", "run", "--rm", "--network", "none", "--cap-drop", "ALL",
           "--security-opt", "no-new-privileges", "--user", f"{os.getuid()}:{os.getgid()}"]
    for src, dst in mounts:
        cmd.extend(["-v", f"{src}:{dst}"])
    for setting in env:
        cmd.extend(["-e", setting])
    subprocess.run([*cmd, IMAGE, *args], check=True)


def write_zip(path, files, prefix=""):
    files = dict(files)
    files["MANIFEST.txt"] = ("\n".join(sorted([*files, "MANIFEST.txt"])) + "\n").encode()
    with ZipFile(path, "w") as archive:
        for name, data in sorted(files.items()):
            info = ZipInfo(prefix + name)
            info.external_attr = 0o100644 << 16
            archive.writestr(info, data, compress_type=ZIP_DEFLATED)


def split_document(data, workbook=False):
    if workbook:
        data = data.split(br"\input{setup}", 1)[1]
    pre, rest = data.split(br"\begin{document}", 1)
    body, tail = rest.split(br"\end{document}", 1)
    if tail.strip():
        raise ValueError("Unexpected content after document")
    return pre.strip() + b"\n", body.strip() + b"\n"


def page_entry(main, degree, mode, variant):
    """Use the distributed main.tex with another body, as a reader's thesis would."""
    for old, new in ((r"\def\DegreeName{bachelor}", rf"\def\DegreeName{{{degree}}}"),
                     (r"\def\OutputMode{electronic}",
                      rf"\def\OutputMode{{{mode}}}\def\PageVariant{{{variant}}}"),
                     (r"\def\BodyFile{content}", r"\def\BodyFile{manual/page-sample}")):
        if main.count(old) != 1:
            raise ValueError(f"main.tex: expected one {old}")
        main = main.replace(old, new)
    return main


def build(ref):
    tree = subprocess.check_output(["git", "rev-parse", "--verify", ref + "^{tree}"],
                                   cwd=ROOT, text=True).strip()

    def read(name):
        return subprocess.check_output(["git", "show", f"{tree}:{name}"], cwd=ROOT)

    print("Packaging tree", tree, flush=True)
    BUILD.mkdir(exist_ok=True)
    common = {name: read("example/" + name) for name in FILES}
    common["LICENSE"] = read("LICENSE")
    for name in ("main.tex", "README.md", "README-zh.md"):
        common[name] = read("packaging/" + name)
    for target in ("content", "workbook"):
        pre, body = split_document(read(f"example/{target}.tex"), target == "workbook")
        common[target + "-preamble.tex"] = pre
        common[target + ".tex"] = body

    dtx = read("sysuthesis.dtx")
    if hashlib.sha256(dtx).hexdigest() != UPSTREAM_SHA256:
        raise ValueError("Review changed upstream class before repackaging")
    with tempfile.TemporaryDirectory(dir=BUILD) as tmp:
        work = Path(tmp)
        (work / "sysuthesis.dtx").write_bytes(dtx)
        (work / "chapters").mkdir()
        for name in ("front-lists.tex", "chapters/symbols.tex", "chapters/abbreviations.tex",
                     "sysuthesis-general.sty", "setup.tex", "identity.tex"):
            (work / name).write_bytes(common[name])
        (work / "charts").mkdir()
        for chart in CHARTS.split():
            path = f"charts/{chart}.tex"
            (work / path).write_bytes(common[path])
        chapters = {path: read("packaging/" + path) for path in MANUAL_FILES}
        (work / "manual").mkdir()
        for path, data in chapters.items():
            (work / path).write_bytes(data)
        for name in ("references.bib", "workbook-references.bib"):
            (work / name).write_bytes(common[name])
        for name in STYLES:
            (work / name).write_bytes(read("example/" + name))
        # Each biblatex style needs its own preamble, Biber job and auxiliary files.
        for version in VERSIONS:
            (work / f"citation-{version}.tex").write_text(
                rf"\PassOptionsToPackage{{style=gb7714-{version}}}{{biblatex}}"
                r"\input{manual/citation-sample}" + "\n")
        for name, *choice in PAGES:
            (work / f"page-{name}.tex").write_text(page_entry(common["main.tex"].decode(), *choice))
        manual = "sysuthesis-manual"
        (work / (manual + ".tex")).write_bytes(read("packaging/" + manual + ".tex"))
        docker("sh", "-ec", """
          cd /work
          xetex -no-shell-escape -halt-on-error -interaction=batchmode sysuthesis.dtx
          for src in citation-*.tex page-*.tex; do
            job=${src%.tex}
            latexmk -norc -silent -xelatex -no-shell-escape -halt-on-error "$src"
            test -s "$job.bbl"
            if grep -E 'Missing character:|Overfull|undefined|Empty bibliography' "$job.log"; then exit 1; fi
            mv "$job.pdf" manual/
          done
          latexmk -norc -silent -xelatex -no-shell-escape -halt-on-error sysuthesis-manual.tex
          test -s sysuthesis-manual.bbl
          if grep -E 'Missing character:|Overfull|Warning:' sysuthesis-manual.log; then exit 1; fi
        """, mounts=[(work, "/work")])
        ctan = {**common, **chapters}
        for preview in PREVIEWS:
            ctan[preview] = (work / preview).read_bytes()
        for ext in ("tex", "pdf"):
            filename = manual + "." + ext
            ctan[filename] = (work / filename).read_bytes()
        (BUILD / (manual + ".pdf")).write_bytes(ctan[manual + ".pdf"])
        write_zip(BUILD / "sysuthesis-general.zip", ctan, "sysuthesis-general/")

        online = dict(common)
        online["build-docker.sh"] = read("packaging/build-docker.sh")
        for name in ("sysuthesis.cls", "sysuvisual.sty"):
            online[name] = (work / name).read_bytes()
        online["upstream/sysuthesis.dtx"] = dtx
        online["upstream/README-CTAN.md"] = read("README-CTAN.md")
        for name in [*STYLES, "BIBLIOGRAPHY.md"]:
            online[name] = read("example/" + name)
        write_zip(BUILD / "sysuthesis-online.zip", online)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--ref", default="HEAD", help="Committed revision or staged tree hash")
    build(parser.parse_args().ref)
