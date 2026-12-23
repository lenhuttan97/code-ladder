#!/usr/bin/env bash
# Needs python3 and git. Runs every example, compares it with expected/<name>.txt, then runs the tests.
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1

fail() { echo "FAIL: $*" >&2; exit 1; }

for expected in expected/*.txt; do
    name="$(basename "$expected" .txt)"
    if [[ $name == broken_* ]]; then
        out="$(python3 "$name.py" 2>&1)" && fail "$name.py must fail"
    else
        out="$(python3 "$name.py")" || fail "$name.py exited with an error"
    fi
    out="${out//"$PWD/"/}"
    [[ "$out" == "$(cat "$expected")" ]] || fail "$name.py: unexpected output: $out"
    echo "ok $name.py"
done

python3 -m unittest -q test_review.py 2>/dev/null || fail "unittest"

echo "PASS"
