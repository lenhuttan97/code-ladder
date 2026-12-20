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

check conditionals.js
check we_do_conditionals.js
check you_do_1.js
check you_do_2.js
check you_do_3.js
check you_do_4.js

check broken_switch_no_break.js
check broken_switch_loose.js
check broken_order.js
check broken_assign.js

check quiz_predict.js

echo "PASS"
