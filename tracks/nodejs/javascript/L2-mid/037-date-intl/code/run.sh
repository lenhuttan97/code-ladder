#!/usr/bin/env bash
# Run every example, compare its output with expected/<name>.txt, then run the tests.
set -euo pipefail
cd "$(dirname "$0")"
export NO_COLOR=1

shopt -s nullglob

fail() { echo "FAIL: $*" >&2; exit 1; }

for expected in expected/*.txt; do
    name="$(basename "$expected" .txt)"
    file="$(ls "$name".*js)"
    out="$(node "$file")" || fail "$file exited with an error"
    out="${out//"$PWD/"/}"
    [[ "$out" == "$(cat "$expected")" ]] || fail "$file: unexpected output: $out"
    echo "ok $file"
done

tests=(*.test.mjs)
if (( ${#tests[@]} )); then
    node --test "${tests[@]}" > /dev/null || fail "tests"
    echo "ok tests"
fi

echo "PASS"
