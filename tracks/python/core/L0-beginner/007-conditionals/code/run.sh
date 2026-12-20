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

check_in grade.py '9' $'Xếp loại: Giỏi\nXong'
check_in grade.py '7' 'Xếp loại: Khá'
check_in grade.py '5.5' 'Xếp loại: Đạt'
check_in grade.py '3' 'Xếp loại: Chưa đạt'
check_in we_do_ticket.py '4' 'Vào cửa miễn phí'
check_in we_do_ticket.py '12' 'Vé thiếu nhi'
check_in we_do_ticket.py '30' 'Vé người lớn'
check_in you_do_1_even_odd.py '8' 'Chẵn'
check_in you_do_1_even_odd.py '7' 'Lẻ'
check_in you_do_2_temp.py '15' 'Lạnh'
check_in you_do_2_temp.py '25' 'Mát'
check_in you_do_2_temp.py '32' 'Nóng'
check_in you_do_3_login.py 'python' 'Đúng'
check_in you_do_3_login.py 'Python' 'Sai'
check_in you_do_4_discount.py '120000' 'Giảm 10%'
check_in you_do_4_discount.py '50000' 'Không giảm'

check_fail_in broken_assign.py '' "SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?"
check_fail_in broken_indent.py '' "IndentationError: expected an indented block after 'if' statement on line 2"
check_fail_in broken_input_compare.py '20' "TypeError: '>=' not supported between instances of 'str' and 'int'"

echo "PASS"
