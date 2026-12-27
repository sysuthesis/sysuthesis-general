"""Test the actual release archives in isolated, offline XeLaTeX jobs."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import argparse
import hashlib
import os
import shutil
import subprocess
import tempfile
from zipfile import ZipFile

from bundles import ROOT, BUILD, FILES, STYLES, UPSTREAM_SHA256, docker

MODES = [(d, m) for d in ("bachelor", "master", "doctor")
         for m in ("blind", "electronic", "print")] + [("bachelor", "guide")]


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
        for file in sysuthesis.cls sysuvisual.sty gb7714-2025.bbx gb7714-2025.cbx; do
            path=$(kpsewhich "$file")
            echo "$file -> $path"
            test "$path" = "/texmf/tex/latex/sysuthesis/$file"
        done
        grep 'GetIdInfo' /texmf/tex/latex/sysuthesis/sysuthesis.cls
    """, mounts=[(source, "/source/sysuthesis.dtx:ro"), (tree, "/texmf")],
        env=["TEXMFHOME=/texmf"])


def unpack(channel, dest):
    expected = set(FILES) | {"main.tex", "LICENSE", "README.md", "README-zh.md",
        "MANIFEST.txt", "content.tex", "content-preamble.tex", "workbook.tex",
        "workbook-preamble.tex"}
    if channel == "ctan":
        filename, prefix = "sysuthesis-general.zip", "sysuthesis-general/"
        expected.update(("sysuthesis-manual.pdf", "sysuthesis-manual.tex"))
    else:
        filename, prefix = "sysuthesis-online.zip", ""
        expected.update([*STYLES, "BIBLIOGRAPHY.md", "sysuthesis.cls", "sysuvisual.sty",
                         "upstream/sysuthesis.dtx", "upstream/README-CTAN.md"])
    with ZipFile(BUILD / filename) as z:
        require(sorted(z.namelist()) == sorted(prefix + n for n in expected), "unexpected ZIP contents")
        require(z.read(prefix + "MANIFEST.txt").decode().splitlines() == sorted(expected), "manifest")
        z.extractall(dest)
    project = dest / prefix
    if channel == "ctan":
        require((project / "sysuthesis-manual.pdf").read_bytes() ==
                (BUILD / "sysuthesis-manual.pdf").read_bytes(), "manual mismatch")
    else:
        entries = [p.name for p in project.rglob("*.tex") if r"\documentclass" in p.read_text()]
        require(entries == ["main.tex"], "ambiguous online main")
    return project


def test(channel, source, jobs):
    with tempfile.TemporaryDirectory(dir=BUILD) as tmp:
        work = Path(tmp)
        project = unpack(channel, work / "source")
        output = work / "pdf"
        output.mkdir()
        mounts, env = [], []
        if channel == "ctan":
            install(work / "texmf", source)
            mounts = [(work / "texmf", "/texmf:ro")]
            env = ["TEXMFHOME=/texmf"]

        def compile_one(choice, variant="", front=None):
            degree, mode = choice
            name = variant or ("guide" if mode == "guide" else f"{degree}-{mode}")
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
            if front:
                (copy / "private").mkdir()
                shutil.copyfile(front, copy / "private/master-front.pdf")
            if mode in ("blind", "guide"):
                (copy / "private").mkdir()
                (copy / "private/identity.tex").write_text(r"\errmessage{Unexpected private input}")
            docker("sysu-build", "main.tex", "--output", name + ".pdf",
                   mounts=[(copy, "/src:ro"), (output, "/out"), *mounts], env=env)
            return output / (name + ".pdf")

        with ThreadPoolExecutor(max_workers=jobs) as pool:
            list(pool.map(compile_one, MODES))
        subprocess.run(["python3", ROOT / "tests/check.py"], check=True,
                       env={**os.environ, "SYSU_PDF_DIR": str(output)})
        guide = output / "guide.pdf"
        subprocess.run(["qpdf", "--check", guide], check=True)
        text = subprocess.check_output(["pdftotext", "-layout", guide, "-"]).decode()
        require(all(word in text for word in ("决策树", "甘特图", "箱线图", "热力图", "Cochran")), "guide")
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
        print(channel, "OK: nine PDFs, guide, mock scan, two alternative styles", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("channel", choices=["online", "ctan", "all"], default="all", nargs="?")
    parser.add_argument("--upstream", type=Path, default=ROOT / "sysuthesis.dtx")
    parser.add_argument("--jobs", type=int, default=2)
    args = parser.parse_args()
    for item in (["online", "ctan"] if args.channel == "all" else [args.channel]):
        test(item, args.upstream.resolve(), args.jobs)
