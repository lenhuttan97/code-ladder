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

check type_conversion.js $'123\n456\n51\n6\nfalse\nfalse'
check we_do_convert.js $'string\nnumber\n26\nTuổi: 25'
check you_do_1.js $'number\n101'
check you_do_2.js $'boolean\ntrue\nfalse'
check you_do_3.js $'string\nGiá trị: 42'

check broken_concat.js $'51\n4\n10'
check broken_nan.js $'NaN\nNaN'
check broken_number_zero.js $'0\n0\n0\nNaN'
check broken_boolean_zero.js $'true\nfalse'

check_fail broken_toFixed_on_string.js "TypeError: \"10\".toFixed is not a function"

echo "PASS"
