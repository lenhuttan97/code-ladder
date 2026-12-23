#!/usr/bin/env bash
# snapall.sh <code dir>...: snapshot every runnable example, then run the tests
T=$(cd "$(dirname "$0")" && pwd)
for d in "$@"; do echo "##### $d"; cd "$d"; fs=$(ls *.py *.js *.mjs 2>/dev/null | grep -vE '^test_|\.test\.|^lib_|^you_do\.|^run_sql' | while read f; do grep -qE '^(# |// )module' "$f" || echo $f; done)
timeout 100 "$T/snap.sh" . $fs
for t in test_*.py; do [ -f "$t" ] && PYTHONDONTWRITEBYTECODE=1 timeout 60 python3 $t 2>&1 | tail -15; done
for t in *.test.js *.test.mjs; do [ -f "$t" ] && timeout 60 node --test $t 2>&1 | grep -E '^. (pass|fail)|not ok|Error|expected|actual' | head -20; done; cd - >/dev/null; done
