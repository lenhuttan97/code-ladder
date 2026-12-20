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

check_in match_menu.py '1' 'Phở bò'
check_in match_menu.py '2' 'Bún chả'
check_in match_menu.py '3' 'Cơm tấm'
check_in match_menu.py '9' 'Món không có trong thực đơn'
check_in we_do_traffic.py 'đỏ' 'Dừng lại'
check_in we_do_traffic.py 'vàng' 'Đi chậm'
check_in we_do_traffic.py 'xanh' 'Đi tiếp'
check_in we_do_traffic.py 'tím' 'Màu không hợp lệ'
check_in you_do_1_season.py '4' 'Xuân'
check_in you_do_1_season.py '7' 'Hạ'
check_in you_do_1_season.py '10' 'Thu'
check_in you_do_1_season.py '12' 'Đông'
check_in you_do_1_season.py '0' 'Tháng không hợp lệ'
check_in you_do_2_grade_match.py '9' 'Giỏi'
check_in you_do_2_grade_match.py '7' 'Khá'
check_in you_do_2_grade_match.py '4' 'Cần cố gắng'
check_in you_do_3_command.py 'begin' 'Bắt đầu'
check_in you_do_3_command.py 'end' 'Dừng'
check_in you_do_3_command.py 'help' 'Trợ giúp'
check_in you_do_3_command.py 'xyz' 'Lệnh lạ'
check_in you_do_4_point.py $'0\n0' 'Gốc tọa độ'
check_in you_do_4_point.py $'5\n0' 'Trên trục x'
check_in you_do_4_point.py $'0\n3' 'Trên trục y'
check_in you_do_4_point.py $'2\n4' 'Điểm khác'

check_fail_in broken_missing_colon.py '' "SyntaxError: expected ':'"
check_fail_in broken_case_indent.py '' "IndentationError: expected an indented block after 'case' statement on line 3"
check_fail_in broken_capture.py '' "SyntaxError: name capture 'other' makes remaining patterns unreachable"

echo "PASS"
