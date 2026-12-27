# SYSUThesis General — v0.1.0

Community-maintained thesis examples and formatting extensions for Sun Yat-sen University. This is an unofficial companion to Renier Tan's sysuthesis class. It provides three degree tracks, anonymous review, electronic and duplex output, and a separate typesetting workbook. Always check your department's current requirements.

## Start without installing software

Import sysuthesis-online.zip in Overleaf or TeXPage. Select main.tex and XeLaTeX. Bachelor theses default to GB/T 7714-2015, master and doctoral theses to GB/T 7714-2025. To switch, change only the style for your degree in setup.tex. The writing ZIP includes the 2015 numeric and both 2025 styles.

## Optional lists and keywords

In content.tex, uncomment the desired lines between `\tableofcontents` and `\mainmatter`. Edit chapters/symbols.tex and chapters/abbreviations.tex for your own entries. The workbook demonstrates all four lists. Use a short caption in brackets for a shorter list entry. In setup.tex, separate both keyword lists with ASCII commas, keeping the same order in both languages.

## Check the output before submission

Search the build log for `SYSUThesis:`. A master's blind review should report `master / blind` and `identity skipped (anonymous)`. For an electronic or print copy, `using sample identity.tex` means the root example is still in use. Check `private/identity.tex`. Verify the latest build succeeded before using an existing PDF, and inspect the text, figures and metadata for identifying details.

## Compile

The online ZIP also works locally. With Docker running, extract the project and run `sh build-docker.sh` beside main.tex on macOS, Linux or Docker-enabled WSL. The first run downloads the image. Open build/main.pdf. The CTAN ZIP omits this launcher and requires a TeX installation.

For native compilation, install full [MacTeX](https://tug.org/mactex/mactex-download.html) or [TeX Live](https://tug.org/texlive/quickinstall.html). With a current upstream TeX Live, missing dependencies for the CTAN archive can be installed with `tlmgr install sysuthesis biblatex biber latexmk biblatex-gb7714-2015`.

Use XeLaTeX, UTF-8 and a recent full TeX Live installation with sysuthesis 1.1.0 (2026-12-15) or newer, its sysuvisual package, Chinese fonts, latexmk and BibLaTeX/Biber with gb7714-2025.bbx and .cbx. The online archive bundles the tested upstream sources and generated class files. The CTAN archive requires the separate upstream installation.

In the folder containing main.tex, run the following command or select main.tex and XeLaTeX in your editor.

```sh
latexmk -xelatex -no-shell-escape main.tex
```

Set DegreeName to bachelor, master or doctor and OutputMode to electronic, blind, print or workbook. Workbook mode ignores the selected degree and also accepts the legacy value guide. Keep the relative folders intact. Edit setup.tex, content.tex, chapters/ and references.bib. Copy identity.tex to private/identity.tex before entering personal details. Review the text, figures and metadata manually before anonymous submission. Upload printed signature pages only to a trusted private project.

Dependencies include ctex, fontspec, unicode-math, etoolbox, booktabs, biblatex-gb7714-2015 (including 2025 styles or install the four 2025 files separately), listings, keytheorems, pdfpages, subcaption, longtable, algorithm2e, TikZ and PGFPlots. The class selects system fonts or substitutes depending on the environment. Only XeLaTeX is supported here.

The default style is gb7714-2015 for bachelor theses and gb7714-2025 for master and doctoral theses. Edit the line for your degree in setup.tex to use another style, including gb7714-2025ay. The online archive includes six unmodified style files by Hu Zhenzhen (LPPL 1.3c or later). See https://github.com/hushidong/biblatex-gb7714-2025 for the sources.

## License and maintenance

Copyright 2026 SYSUThesis Community. This work is maintained by the contributors of https://github.com/sysuthesis/sysuthesis-general under the LaTeX Project Public License, version 1.3c or later. Maintenance status: maintained. The companion work consists of the files listed in MANIFEST.txt except the separately attributed upstream files. Build the manual with latexmk -xelatex sysuthesis-manual.tex from this directory. Keep manual/, charts/, chapters/, front-lists.tex and workbook-references.bib next to the manual source. The examples use Biber with gb7714-2025, keytheorems, algorithm2e, subcaption, longtable and the mwe test image. Noto Serif and Sans CJK SC are preferred with Fandol as fallback. The manual uses tcolorbox, listings, xeCJK-listings and the Inconsolata fonts (inconsolata). Each chart and its code listing share the same source file.

The upstream class and sysuvisual are maintained by Renier Tan, copyright 2024–2026, LPPL 1.3c or later. https://ctan.org/pkg/sysuthesis · https://github.com/irenier/sysuthesis

Report companion issues at https://github.com/sysuthesis/sysuthesis-general/issues.
