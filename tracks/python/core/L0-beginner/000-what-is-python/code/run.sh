#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"

out="$(python3 loop_vs_sum.py)"
echo "$out"
grep -qF "Hai kết quả giống nhau: True" <<<"$out" || { echo "FAIL: totals differ" >&2; exit 1; }
grep -qF "sum() nhanh hơn: True" <<<"$out" || { echo "FAIL: sum() is not faster" >&2; exit 1; }

zen="$(python3 you_do_1_zen.py)"
grep -qF "Readability counts." <<<"$zen" || { echo "FAIL: Zen of Python missing" >&2; exit 1; }

echo "PASS"
