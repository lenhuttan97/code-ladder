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

check data_types_demo.py $'20 <class \'int\'>\n19.5 <class \'float\'>\nMinh <class \'str\'>\nTrue <class \'bool\'>'
check we_do_conversions.py $'Năm tuổi: 12\nSang năm: 13\nĐiểm: 10.0\nThành chuỗi: 12!'
check you_do_1_types.py $'<class \'int\'>\n<class \'float\'>\n<class \'str\'>\n<class \'bool\'>'
check you_do_2_receipt.py $'Số lượng: 3\nĐơn giá: 12.5\nTổng: 37.5'
check you_do_3_bool_values.py $'False\nTrue\nFalse\nTrue'

check_fail broken_concat.py 'TypeError: can only concatenate str (not "int") to str'
check_fail broken_int_text.py "ValueError: invalid literal for int() with base 10: '12.5'"
check_fail broken_bool_case.py "NameError: name 'true' is not defined"

echo "PASS"
