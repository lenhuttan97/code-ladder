#!/usr/bin/env bash
# Run every example in a throwaway repository and compare its output with expected/<name>.txt.
set -euo pipefail
cd "$(dirname "$0")"

fail() { echo "FAIL: $*" >&2; exit 1; }

for expected in expected/*.txt; do
    name="$(basename "$expected" .txt)"
    out="$(bash "$name.sh")" || fail "$name.sh exited with an error"
    [[ "$out" == "$(cat "$expected")" ]] || fail "$name.sh: unexpected output: $out"
    echo "ok $name.sh"
done

echo "PASS"
