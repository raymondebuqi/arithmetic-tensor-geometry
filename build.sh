#!/bin/sh
# SPDX-License-Identifier: 0BSD
# Build from a checked-out tree. No network access or shell escape is needed.
set -eu
cd "$(dirname "$0")"

build_book() (
    lang=$1
    case "$lang" in
        en) folder=. ;;
        zh) folder=zh ;;
    esac
    mkdir -p "build/$lang"
    out=$(cd "build/$lang" && pwd)
    cd "$folder/src"
    for pass in 1 2 3
    do
        printf '%s - XeLaTeX pass %s of 3\n' "$lang" "$pass"
        xelatex -no-shell-escape -interaction=nonstopmode -file-line-error \
            -halt-on-error -output-directory="$out" main.tex >"$out/pass-$pass.log" || {
            tail -n 40 "$out/pass-$pass.log"
            exit 1
        }
    done
    cp "$out/main.pdf" ../Arithmetic-Tensor-Geometry.pdf
    printf 'Created %s/Arithmetic-Tensor-Geometry.pdf\n' "$(cd .. && pwd)"
)

case "${1:-en}" in
    en|zh) build_book "${1:-en}" ;;
    all) build_book en; build_book zh ;;
    *) printf 'Usage: sh build.sh [en|zh|all]\n' >&2; exit 2 ;;
esac
