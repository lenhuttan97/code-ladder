#!/usr/bin/env bash
# snap.sh <code dir> <file>...: record real output as expected/<name>.txt
cd "$1"; shift; mkdir -p expected
export PYTHONDONTWRITEBYTECODE=1 NO_COLOR=1
for f in "$@"; do case $f in *.py) r=python3;; *.js|*.mjs|*.cjs) r="node $(sed -n "1s#^// Run with: node \(--.*\) [^ ]*\$#\1#p" "$f")";; *.sh) r=bash;; *.java) r=java;; esac
o="expected/${f%.*}.txt"
case $f in broken_*) $r "$f" > "$o" 2>&1 && echo "DID NOT FAIL $f";; *) $r "$f" > "$o" || echo "EXIT $? $f";; esac
case $f in broken_*js) sed -i "/^    at /d; /^Node.js v/d" "$o";; esac; sed -i "s#file://$PWD/##g; s#$PWD/##g" "$o"; echo "--- $f"; cat "$o"; done
