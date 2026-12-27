#!/bin/sh
# Compile the extracted project with the SYSUThesis image.
set -eu
cd "$(dirname "$0")"
if [ ! -f main.tex ] || [ ! -f sysuthesis.cls ]; then
    echo '请先完整解压 sysuthesis-online.zip，确保脚本与 main.tex、sysuthesis.cls 同级。' >&2
    exit 1
fi
if ! command -v docker >/dev/null 2>&1 || ! docker info >/dev/null 2>&1; then
    echo '请安装并启动 Docker，然后运行 docker version 检查服务端。' >&2
    exit 1
fi
mkdir -p build
docker run --rm --network none --cap-drop ALL --security-opt no-new-privileges \
    --user "$(id -u):$(id -g)" -v "$PWD:/src:ro" -v "$PWD/build:/out" \
    ghcr.io/sysuthesis/texlive:debian13 sysu-build main.tex
echo '已生成 build/main.pdf'
