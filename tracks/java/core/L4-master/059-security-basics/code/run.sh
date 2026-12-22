#!/usr/bin/env bash
# Compile everything, run every example, compare its output with expected/<Name>.txt, then run the tests.
# A Broken* example must fail; its stack trace lines are not compared.
# A first line "// Run with: java <flags> <Name>" adds JVM flags.
set -euo pipefail
cd "$(dirname "$0")"
export LC_ALL=C.UTF-8

shopt -s nullglob

fail() { echo "FAIL: $*" >&2; exit 1; }

out="$(mktemp -d)"
trap 'rm -rf "$out"' EXIT
javac -Xlint:all,-serial -d "$out" ./*.java || fail "javac"

for expected in expected/*.txt; do
    name="$(basename "$expected" .txt)"
    flags="$(sed -n '1s#^// Run with: java \(-.*\) [^ ]*$#\1#p' "$name.java")"
    status=0
    if [[ "$name" == Broken* ]]; then
        actual="$(java $flags -cp "$out" "$name" 2>&1 | grep -vP '^\tat ')" || status=$?
        [[ $status -ne 0 ]] || fail "$name must fail"
    else
        actual="$(java $flags -cp "$out" "$name")" || fail "$name exited with an error"
    fi
    [[ "$actual" == "$(cat "$expected")" ]] || fail "$name: unexpected output: $actual"
    echo "ok $name"
done

for test in *Test.java; do
    java -ea -cp "$out" "${test%.java}" > /dev/null || fail "$test"
    echo "ok ${test%.java}"
done

echo "PASS"
