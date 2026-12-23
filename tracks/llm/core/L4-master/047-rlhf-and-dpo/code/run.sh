#!/usr/bin/env bash
# image: ladder-llm:cpu
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 NO_COLOR=1 COLUMNS=100

fail() { echo "FAIL: $*" >&2; exit 1; }

for expected in expected/*.txt; do
    file="$(basename "$expected" .txt).py"
    out="$(python3 "$file")" || fail "$file exited with an error"
    [[ "$out" == "$(cat "$expected")" ]] || fail "$file: unexpected output: $out"
    echo "ok $file"
done

python3 -m unittest -q test_*.py || fail "unittest"
echo "PASS"
