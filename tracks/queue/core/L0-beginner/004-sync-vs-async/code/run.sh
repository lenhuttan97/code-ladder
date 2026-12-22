#!/usr/bin/env bash
# Run each example in a temporary copy and compare it with expected/<name>.txt.
# broken_*.py must fail; its expected file holds the error line.
set -euo pipefail
cd "$(dirname "$0")"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
cp -r . "$tmp"
cd "$tmp"
export PYTHONIOENCODING=utf-8 PYTHONDONTWRITEBYTECODE=1

# Real waiting times change from run to run; test_waiting.py checks their size.
hide_times() { sed -E 's/[0-9.]+ giây/N giây/'; }

fail() { echo "FAIL: $*" >&2; exit 1; }

for expected in expected/*.txt; do
    name="$(basename "$expected" .txt)"
    rm -f ./*.db
    if [[ "$name" == broken_* ]]; then
        if out="$(python3 "$name.py" 2>&1)"; then fail "$name.py should fail"; fi
        out="$(grep -E '^[A-Za-z.]+Error: ' <<<"$out" | tail -n 1)"
    elif [[ -f "$name.sh" ]]; then
        out="$(bash "$name.sh")" || fail "$name.sh exited with an error"
    else
        out="$(python3 "$name.py")" || fail "$name.py exited with an error"
    fi
    [[ "$(hide_times <<<"$out")" == "$(hide_times <"$expected")" ]] || fail "$name: unexpected output: $out"
    echo "ok $name"
done

python3 test_waiting.py || fail "test_waiting.py"

echo "PASS"
