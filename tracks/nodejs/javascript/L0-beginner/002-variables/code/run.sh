#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"

check() {
  local file="$1" expected="$2"
  local out
  out="$(node "$file")"
  echo "$out"
  [[ "$out" == "$expected" ]] || { echo "FAIL: $file output mismatch" >&2; exit 1; }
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

check variables.js $'Tên: Minh tuổi: 20\nNăm sinh: 2006'
check we_do_swap.js $'Trước: trái phải\nSau: phải trái'
check you_do_1.js $'Tên thú cưng: Miu\nTuổi: 2'
check you_do_2.js $'Hà Nội Việt Nam\nHà Nội, Việt Nam'
check you_do_3.js $'Giá: 15000 đồng\nSố lượng: 4'

check_fail broken_const_redeclare.js "SyntaxError: Identifier 'x' has already been declared"
check_fail broken_const_reassign.js "TypeError: Assignment to constant variable."
check_fail broken_tdz.js "ReferenceError: Cannot access 'y' before initialization"
check_fail broken_bad_name.js "SyntaxError: Invalid or unexpected token"

echo "PASS"
