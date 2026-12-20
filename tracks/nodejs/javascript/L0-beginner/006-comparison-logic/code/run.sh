#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"

check() {
  local file="$1"
  local expected="${file%.js}.expected"
  local out
  out="$(node "$file")"
  echo "$out"
  printf '%s\n' "$out" | diff -q - "$expected" >/dev/null || { echo "FAIL: $file output mismatch" >&2; exit 1; }
}

check comparison.js
check we_do_comparison.js
check you_do_1.js
check you_do_2.js
check you_do_3.js
check you_do_4.js

check broken_eq_loose.js
check broken_strict_number_string.js
check broken_nan.js
check broken_or_vs_nullish.js

check quiz_predict.js

echo "PASS"
