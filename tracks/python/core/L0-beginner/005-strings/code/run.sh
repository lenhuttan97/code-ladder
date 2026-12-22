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

check strings_demo.py $'Xin chào, Lan!\nTên dài 3 ký tự\nChữ đầu: L\nChữ cuối: n\nHai chữ đầu: La\nLặp: hahaha\nLan có 3 ký tự.'
check we_do_id_card.py $'Mã thẻ: AB-2026-07\nSố thứ tự: 07\nNăm: 2026\nChào Minh, năm 2026 bạn 20 tuổi.'
check you_do_1_slice.py $'P\nn\nPyt\n6'
check you_do_2_concat.py $'Hà Nội\nAbAbAb'
check you_do_3_fstring.py 'An mua 2 món hết 100000 đồng.'
check you_do_4_compare.py $'False\nTrue\nTrue\nFalse'

check_fail broken_index.py "IndexError: string index out of range"
check_fail broken_immutable.py "TypeError: 'str' object does not support item assignment"
check_fail broken_fstring_brace.py "SyntaxError: f-string: expecting '}'"

echo "PASS"
