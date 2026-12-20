#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"

check_in() {
  local file="$1" input="$2" expected="$3"
  local out
  out="$(printf '%s\n' "$input" | python3 "$file")"
  echo "$out"
  [[ "$out" == *"$expected"* ]] || { echo "FAIL: $file missing '$expected': $out" >&2; exit 1; }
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

check_in input_demo.py $'Lan\n20' $'Chào Lan!\nNăm sau bạn 21 tuổi.'
check_in we_do_bill.py $'3\n12.5' 'Tổng: 37.5'
check_in you_do_1_greet.py 'Minh' 'Chào Minh!'
check_in you_do_2_age.py '20' 'Năm sau bạn 21 tuổi.'
check_in you_do_3_sum.py $'4\n5' $'Tổng: 9\nTích: 20'
check_in you_do_4_score.py '7.5' 'Điểm sau cộng: 8.0'

check_fail_in broken_no_cast.py '20' 'TypeError: can only concatenate str (not "int") to str'
check_fail_in broken_int_decimal.py '12.5' "ValueError: invalid literal for int() with base 10: '12.5'"
check_fail_in broken_text_number.py 'hai mươi' "ValueError: invalid literal for int() with base 10: 'hai mươi'"

echo "PASS"
