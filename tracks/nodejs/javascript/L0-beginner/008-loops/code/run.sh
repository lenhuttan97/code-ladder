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

check loops.js
check we_do_loops.js
check you_do_1.js
check you_do_2.js
check you_do_3.js
check you_do_4.js

check broken_loop_boundary.js
check broken_break_continue.js
check broken_loop_extra.js

check quiz_predict.js

echo "PASS"
