#!/usr/bin/env bash
# snapn.sh <code dir>...: in parallel, record output of every .mjs without "// module" and run the tests
export NO_COLOR=1
one(){ cd "$1"; f=$2; e=$(mktemp); timeout 40 node $f > expected/${f%.*}.txt 2> $e; s=$?; sed -i "s#$PWD/##g" expected/${f%.*}.txt; echo "--- $(basename $(dirname $PWD))/$f$([ $s -ne 0 ] && echo " EXIT $s"; head -5 $e)
$(cat expected/${f%.*}.txt)"; rm -f $e; }
for d in "$@"; do mkdir -p $d/expected; for f in $(cd $d; grep -LE '^// module' *.mjs *.js 2>/dev/null | grep -v '\.test\.'); do one $d $f & done
if ls $d/*.test.mjs >/dev/null 2>&1; then (cd $d; o=$(timeout 50 node --test *.test.mjs 2>&1 | grep -E '^. (pass|fail)|not ok|rror:|expected|actual' | head -12); echo "=== tests $(basename $(dirname $d)): $o") & fi; done; wait
