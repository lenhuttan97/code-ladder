#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"

check() {
  local file="$1" expected="$2"
  local out
  out="$(python3 "$file")"
  echo "$out"
  [[ "$out" == "$expected" ]] || { echo "FAIL: $file output mismatch" >&2; exit 1; }
}

check_in() {
  local file="$1" input="$2" expected="$3"
  local out
  out="$(printf '%s\n' "$input" | python3 "$file")"
  echo "$out"
  [[ "$out" == *"$expected"* ]] || { echo "FAIL: $file missing '$expected': $out" >&2; exit 1; }
}

check_fail() {
  local file="$1" pattern="$2"
  local out
  if out="$(python3 "$file" 2>&1)"; then
    echo "FAIL: $file should fail" >&2
    exit 1
  fi
  grep -qF "$pattern" <<<"$out" || { echo "FAIL: $file missing '$pattern': $out" >&2; exit 1; }
}

check loops_demo.py $'Đếm ngược: 3\nĐếm ngược: 2\nĐếm ngược: 1\nHết!\nTổng 1..5: 15\nBước nhảy: 10\nBước nhảy: 7\nBước nhảy: 4\nBước nhảy: 1'
check we_do_skip_break.py $'Cộng: 1\nCộng: 2\nCộng: 3\nCộng: 5\nCộng: 6\nCộng: 7\nTổng: 24'
check you_do_1_sum_range.py 'Tổng: 55'
check_in you_do_2_countdown.py '3' $'3\n2\n1\nHết!'
check you_do_3_multiplication.py $'3 x 1 = 3\n3 x 2 = 6\n3 x 3 = 9\n3 x 4 = 12\n3 x 5 = 15'
check you_do_4_skip_break.py $'1\n2\n4\n5\n7\n8'

check_fail broken_for_int.py "TypeError: 'int' object is not iterable"
check_fail broken_while_colon.py "SyntaxError: expected ':'"
check_fail broken_range_zero.py "ValueError: range() arg 3 must not be zero"

echo "PASS"
