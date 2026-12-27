#!/bin/sh
# 仅使用示例生成模拟前置页，不读写用户的 private 目录。
set -eu
cd "$(dirname "$0")/.."
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
mkdir -p "$tmp/example/private"
cp sysuthesis.dtx build-docker "$tmp/"
cp -R example/chapters "$tmp/example/"
cp example/*.bbx example/*.cbx example/sysuthesis-general.sty example/*.tex example/references.bib "$tmp/example/"
for degree in master doctor; do
    src="build/$degree-print.pdf"
    front="$tmp/example/private/$degree-front.pdf"
    # 故意对调两页，确保导入真正生效，正文页序保持不变。
    qpdf "$src" --pages . 3,2,1,4,5 -- "$front"
    "$tmp/build-docker" "$degree" electronic > "$tmp/valid.log" || { tail -40 "$tmp/valid.log"; exit 1; }
    out="$tmp/build/$degree-electronic.pdf"
    pdftotext -layout -f 1 -l 1 "$out" - | grep -q '答辩委员会'
    pdftotext -layout -f 6 "$src" "$tmp/expected"
    pdftotext -layout -f 6 "$out" "$tmp/actual"
    cmp "$tmp/expected" "$tmp/actual"
    echo "$degree front replacement OK"
done
qpdf build/master-print.pdf --pages . 1-4 -- "$tmp/example/private/master-front.pdf"
if "$tmp/build-docker" master electronic > "$tmp/invalid.log" 2>&1; then
    echo "Unexpected success for invalid input" >&2
    exit 1
fi
grep -q 'Expected exactly five front pages' "$tmp/invalid.log"
echo "Invalid page count rejected"
