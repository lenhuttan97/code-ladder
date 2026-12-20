#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"

check_in() {
  local file="$1" input="$2" expected="$3"
  local out line
  out="$(printf '%s\n' "$input" | python3 "$file")"
  echo "$out"
  while IFS= read -r line; do
    [[ "$out" == *"$line"* ]] || { echo "FAIL: $file missing '$line': $out" >&2; exit 1; }
  done <<<"$expected"
}

check_fail_in() {
  local file="$1" input="$2" pattern="$3"
  local out
  if out="$(printf '%s\n' "$input" | python3 "$file" 2>&1)"; then
    echo "FAIL: $file should fail" >&2
    exit 1
  fi
  grep -qF "$pattern" <<<"$out" || { echo "FAIL: $file missing '$pattern': $out" >&2; exit 1; }
}

check_in guess_demo.py $'50\n10\n16' $'Số bí mật nhỏ hơn\nSố bí mật lớn hơn\nĐúng rồi!'
check_in number_guess.py $'50\n10\n16' $'Đúng rồi! Bạn đoán đúng sau 3 lần.\nCác lần đã đoán: [50, 10, 16]'
check_in you_do_1_fixed.py $'5\n9\n7' $'Số bí mật lớn hơn\nSố bí mật nhỏ hơn\nĐúng rồi!'
check_in you_do_2_count.py $'3\n8\n6' 'Đúng rồi! Bạn đoán 3 lần.'
check_in you_do_3_history.py $'50\n50\n10\n16' $'Bạn đã đoán số này rồi\nĐúng rồi! Các số đã đoán: [50, 10, 16]'
check_in you_do_4_limit.py $'25\n41' 'Đúng rồi! Bạn đoán đúng sau 2 lần.'
check_in you_do_4_limit.py $'10\n20\n30\n40\n50' 'Hết lượt! Số bí mật là 41.'

check_fail_in broken_no_import.py '' "NameError: name 'random' is not defined. Did you forget to import 'random'?"
check_fail_in broken_int_compare.py '20' "TypeError: '<' not supported between instances of 'str' and 'int'"
check_fail_in broken_randint_order.py '' 'ValueError: empty range in randint(100, 1)'

echo "PASS"
