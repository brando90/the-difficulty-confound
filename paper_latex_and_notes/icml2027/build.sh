#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p _build
latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=_build 00_main.tex
cp _build/00_main.pdf 00_main_icml2027.pdf
echo "BUILT: $(pwd)/00_main_icml2027.pdf"
