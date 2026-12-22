#!/usr/bin/env bash
# Run every example, compare its output with expected/<name>.txt, then run the tests.
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1

shopt -s nullglob

fail() { echo "FAIL: $*" >&2; exit 1; }

for expected in expected/*.txt; do
    name="$(basename "$expected" .txt)"
    out="$(python3 "$name.py")" || fail "$name.py exited with an error"
    out="${out//"$PWD/"/}"
    [[ "$out" == "$(cat "$expected")" ]] || fail "$name.py: unexpected output: $out"
    echo "ok $name.py"
done

for test in test_*.py; do
    python3 "$test" 2> /dev/null || fail "$test"
    echo "ok $test"
done

echo "PASS"
