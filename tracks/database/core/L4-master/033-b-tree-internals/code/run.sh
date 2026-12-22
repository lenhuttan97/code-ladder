#!/usr/bin/env bash
# Run every example, compare its output with expected/<name>.txt, then run the tests.
# A broken_* example must fail, with exactly the recorded error.
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 NO_COLOR=1

shopt -s nullglob

fail() { echo "FAIL: $*" >&2; exit 1; }

for expected in expected/*.txt; do
    name="$(basename "$expected" .txt)"
    status=0
    if [[ "$name" == broken_* ]]; then
        out="$(python3 "$name.py" 2>&1)" || status=$?
        [[ $status -ne 0 ]] || fail "$name.py must fail"
    else
        out="$(python3 "$name.py")" || fail "$name.py exited with an error"
    fi
    out="${out//"$PWD/"/}"
    [[ "$out" == "$(cat "$expected")" ]] || fail "$name.py: unexpected output: $out"
    echo "ok $name.py"
done

for test in test_*.py; do
    python3 "$test" 2> /dev/null || fail "$test"
    echo "ok $test"
done

echo "PASS"
