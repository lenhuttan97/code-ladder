#!/usr/bin/env bash
# Run every example and compare its output with expected/<name>.txt, then run the tests.
# The .sh examples work in throwaway repositories.
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1

shopt -s nullglob

fail() { echo "FAIL: $*" >&2; exit 1; }

for expected in expected/*.txt; do
    name="$(basename "$expected" .txt)"
    if [[ -f "$name.py" ]]; then command=(python3 "$name.py"); else command=(bash "$name.sh"); fi
    out="$("${command[@]}")" || fail "$name exited with an error"
    [[ "$out" == "$(cat "$expected")" ]] || fail "$name: unexpected output: $out"
    echo "ok $name"
done

for test in test_*.py; do
    python3 "$test" 2> /dev/null || fail "$test"
    echo "ok $test"
done

echo "PASS"
