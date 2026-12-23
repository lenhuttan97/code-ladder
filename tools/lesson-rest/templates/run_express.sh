#!/usr/bin/env bash
# image: ladder-express
# Needs the packages in package.json (npm install); the ladder-express image already has them.
# Run every example, compare its output with expected/<name>.txt, then run the tests.
# RECORD=1 rewrites the existing expected/ files (create them empty first).
# A broken_* example must fail; its stack trace lines are not compared. A first line "// Run with: node <flags> <file>" adds flags.
set -euo pipefail
cd "$(dirname "$0")"
export NO_COLOR=1

shopt -s nullglob

fail() { echo "FAIL: $*" >&2; exit 1; }

for expected in expected/*.txt; do
    name="$(basename "$expected" .txt)"
    file="$(ls "$name".*js)"
    flags="$(sed -n '1s#^// Run with: node \(--.*\) [^ ]*$#\1#p' "$file")"
    status=0
    if [[ "$name" == broken_* ]]; then
        out="$(node $flags "$file" 2>&1 | grep -vE '^(    at |Node.js v)')" || status=$?
        [[ $status -ne 0 ]] || fail "$file must fail"
    else
        out="$(node $flags "$file")" || fail "$file exited with an error"
    fi
    out="${out//"file://$PWD/"/}"
    out="${out//"$PWD/"/}"
    out="${out//\/node_modules/node_modules}" # the image has the packages installed at /node_modules
    if [[ ${RECORD:-} ]]; then echo "$out" > "$expected"; echo "--- $name"; echo "$out"; fi
    [[ "$out" == "$(cat "$expected")" ]] || fail "$file: unexpected output: $out"
    echo "ok $file"
done

tests=(*.test.*js)
if (( ${#tests[@]} )); then
    node --test "${tests[@]}" > /dev/null || fail "tests"
    echo "ok tests"
fi

echo "PASS"
