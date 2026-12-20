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

check_fail() {
  local file="$1" pattern="$2"
  local out
  if out="$(python3 "$file" 2>&1)"; then
    echo "FAIL: $file should fail" >&2
    exit 1
  fi
  grep -qF "$pattern" <<<"$out" || { echo "FAIL: $file missing '$pattern': $out" >&2; exit 1; }
}

check arithmetic_demo.py $'a + b = 9\na - b = 5\na * b = 14\na / b = 3.5\na // b = 3\na % b = 1\na ** b = 49\nCó ngoặc: 27\nKhông ngoặc: 13'
check we_do_total.py $'Tổng tiền: 360\nChia đều 5 người: 72.0\nChia đều 5 người, phần nguyên: 72\nCòn dư: 0'
check you_do_1_c_to_f.py '30 độ C bằng 86.0 độ F'
check you_do_2_comparisons.py $'True\nFalse\nFalse\nTrue\nTrue'
check you_do_3_logic.py $'True\nTrue\nFalse'
check you_do_4_days.py '50 giờ = 2 ngày 2 giờ'

check_fail broken_div_zero.py "ZeroDivisionError: division by zero"
check_fail broken_str_minus.py "TypeError: unsupported operand type(s) for -: 'str' and 'int'"
check_fail broken_compare_type.py "TypeError: '>' not supported between instances of 'str' and 'int'"

echo "PASS"
