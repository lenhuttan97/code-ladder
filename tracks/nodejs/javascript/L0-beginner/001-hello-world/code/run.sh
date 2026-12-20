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

check hello.js $'Chào JavaScript!\nTôi chạy chương trình đầu tiên bằng Node.js.'
check we_do_name_card.js $'=== DANH THIẾP ===\nTên: Lan\nLớp: JavaScript L0'
check you_do_1.js $'Mình tên là Lan.\nMình đang học lập trình JavaScript.'
check you_do_2.js $'Dòng 1\nDòng 2\nDòng 3'
check you_do_3.js $'Bắt đầu\nNode.js chạy file .js từ trên xuống dưới\nKết thúc'

check_fail broken_typo.js "TypeError: console.lag is not a function"
check_fail broken_missing_quote.js "SyntaxError: Invalid or unexpected token"
check_fail broken_alert.js "ReferenceError: alert is not defined"

echo "PASS"
