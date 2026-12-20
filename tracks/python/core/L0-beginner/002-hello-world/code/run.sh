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

check hello_variables.py $'Tên: Lan\nTuổi: 20\nThành phố: Hà Nội\nSang năm, tuổi: 21'
check we_do_swap.py $'Trước: trái phải\nSau: phải trái'
check you_do_1.py $'Tên thú cưng: Miu\nTuổi: 2'
check you_do_2.py $'A-B-C\nkhông xuống dòng cùng dòng'
check you_do_3.py $'Giá: 15000 đồng\nSố lượng: 4'

check_fail broken_undefined_var.py "NameError: name 'city' is not defined"
check_fail broken_bad_name.py "SyntaxError: invalid decimal literal"
check_fail broken_case.py "NameError: name 'name' is not defined"

echo "PASS"
