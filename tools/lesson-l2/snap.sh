#!/usr/bin/env bash
# snap.sh <code dir> <file>...: record real output as expected/<name>.txt
cd "$1"; shift; mkdir -p expected
for f in "$@"; do case $f in *.py) r=python3;; *.js|*.mjs) r=node;; *.sh) r=bash;; esac
PYTHONDONTWRITEBYTECODE=1 NO_COLOR=1 $r "$f" > "expected/${f%.*}.txt" || echo "EXIT $? $f"; sed -i "s#$PWD/##g" "expected/${f%.*}.txt"; echo "--- $f"; cat "expected/${f%.*}.txt"; done
