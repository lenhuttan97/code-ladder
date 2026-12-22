#!/usr/bin/env bash
# Run every example, compare its output with expected/<name>.txt, then run the tests.
# A broken_* example must fail; its stack trace lines are not compared. A first line "// Run with: node <flags> <file>" adds flags.
set -euo pipefail
cd "$(dirname "$0")"
export NO_COLOR=1

bash build.sh

shopt -s nullglob

fail() { echo "FAIL: $*" >&2; exit 1; }

for expected in expected/*.txt; do
    name="$(basename "$expected" .txt)"
    file="$(ls "$name".*js)"
    flags="$(sed -n '1s#^// Run with: node \(--.*\) [^ ]*$#\1#p' "$file")"
    status=0
    if [[ "$name" == broken_* ]]; then
        out="$(node $flags "$file" 2>&1 | grep -v '^    at ')" || status=$?
        [[ $status -ne 0 ]] || fail "$file must fail"
    else
        out="$(node $flags "$file")" || fail "$file exited with an error"
    fi
    out="${out//"file://$PWD/"/}"
    out="${out//"$PWD/"/}"
    [[ "$out" == "$(cat "$expected")" ]] || fail "$file: unexpected output: $out"
    echo "ok $file"
done

tests=(*.test.*js)
if (( ${#tests[@]} )); then
    node --test "${tests[@]}" > /dev/null || fail "tests"
    echo "ok tests"
fi

echo "PASS"
