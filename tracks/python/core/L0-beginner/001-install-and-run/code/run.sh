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

check hello.py $'Xin chào, mình đang học Python!\nHôm nay mình chạy chương trình đầu tiên.'
check we_do_name_card.py $'=== DANH THIẾP ===\nTên: Lan\nLớp: Python L0'
check you_do_1.py $'Mình tên là Lan.\nMình đang học lập trình Python.'
check you_do_2.py $'Dòng 1\nDòng 2\nDòng 3'
check you_do_3.py $'Bắt đầu\nPython chạy file .py từ trên xuống dưới\nKết thúc'

check_fail broken_typo.py "NameError: name 'prnt' is not defined"
check_fail broken_missing_quote.py "SyntaxError: unterminated string literal"
check_fail broken_repl_prompt.py "SyntaxError: invalid syntax"
check_fail helo.py "No such file or directory"

echo "PASS"
