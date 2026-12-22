#!/usr/bin/env bash
# Run every example with the single-file launcher and compare its output with expected/<Name>.txt.
# Broken*.java must fail to compile with exactly the expected message.
set -euo pipefail
cd "$(dirname "$0")"

fail() { echo "FAIL: $*" >&2; exit 1; }

check() {
    local expected="$1" name status=0 out
    name="$(basename "$expected" .txt)"
    out="$(java -XX:-UsePerfData "$name.java" 2>&1)" || status=$?
    [[ "$out" == "$(cat "$expected")" ]] || fail "$name.java: unexpected output: $out"
    if [[ "$name" == Broken* ]]; then
        [[ $status -ne 0 ]] || fail "$name.java must not compile"
    else
        [[ $status -eq 0 ]] || fail "$name.java exited with $status"
    fi
    echo "ok $name.java"
}

# Checks.java uses SalesReport.java, so it is compiled together with it.
classes="$(mktemp -d)"
trap 'rm -rf "$classes"' EXIT
javac -d "$classes" SalesReport.java Checks.java || fail "javac"
[[ "$(java -cp "$classes" Checks | grep -c '^ok ')" == 7 ]] || fail "Checks"
echo "ok Checks"

pids=()
for expected in expected/*.txt; do
    check "$expected" &
    pids+=($!)
done
for pid in "${pids[@]}"; do wait "$pid"; done

echo "PASS"
