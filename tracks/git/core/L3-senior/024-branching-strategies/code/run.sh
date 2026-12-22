#!/usr/bin/env bash
# Run every example, compare its output with expected/<name>.txt, then run measurements and tests.
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 NO_COLOR=1
shopt -s nullglob

fail() { echo "FAIL: $*" >&2; exit 1; }

run() {
    case "$1" in
        *.py) python3 "$1" ;;
        *.sh) bash "$1" ;;
        *.mjs | *.js | *.ts) node --no-warnings "$1" ;;
        *.java) java "$1" ;;
    esac
}

for expected in expected/*.txt; do
    name="$(basename "$expected" .txt)"
    files=("$name".*)
    status=0
    out="$(run "${files[0]}" 2>&1)" || status=$?
    out="${out//"$PWD/"/}"
    [[ "$out" == "$(cat "$expected")" ]] || fail "${files[0]}: unexpected output: $out"
    [[ $status -eq 0 || "$name" == broken_* ]] || fail "${files[0]} must not fail"
    echo "ok ${files[0]}"
done

for file in measure_*.*; do
    run "$file" > /dev/null || fail "$file"
    echo "ok $file"
done

for test in test_*.py; do
    python3 "$test" 2> /dev/null || fail "$test"
    echo "ok $test"
done

tests=(*.test.mjs *.test.js *.test.ts)
if [[ ${#tests[@]} -gt 0 ]]; then
    node --no-warnings --test "${tests[@]}" > /dev/null || fail "node tests"
    echo "ok ${tests[*]}"
fi

echo "PASS"
