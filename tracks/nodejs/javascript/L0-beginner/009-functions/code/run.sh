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

check_fail() {
  local file="$1" pattern="$2"
  local out
  if out="$(node "$file" 2>&1)"; then
    echo "FAIL: $file should fail" >&2
    exit 1
  fi
  grep -qF "$pattern" <<<"$out" || { echo "FAIL: $file missing '$pattern': $out" >&2; exit 1; }
}

check functions.js
check we_do_functions.js
check you_do_1.js
check you_do_2.js
check you_do_3.js
check you_do_4.js

check_fail broken_arrow_tdz.js "Chào Lan"
check_fail broken_arrow_tdz.js "ReferenceError: Cannot access 'tinh' before initialization"
check broken_no_return.js
check broken_forgot_parens.js

check quiz_predict.js

echo "PASS"
