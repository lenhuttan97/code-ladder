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

check operators.js $'13\n7\n30\n3.3333333333333335\nInfinity\n1\n1\n2\n1000\n52\n2\n1\n2\n14\n20'
check we_do_operators.js $'16\n25\n5'
check you_do_1.js $'10\n4\n21'
check you_do_2.js $'85'
check you_do_3.js $'2'
check you_do_4.js $'24'

check broken_postfix_assign.js $'5'
check broken_precedence.js $'4'

check_fail broken_increment_literal.js "SyntaxError: Invalid left-hand side expression in postfix operation"
check_fail broken_increment_const.js "TypeError: Assignment to constant variable."

echo "PASS"
