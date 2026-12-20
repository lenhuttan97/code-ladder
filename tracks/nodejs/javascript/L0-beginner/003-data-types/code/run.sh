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

check data_types.js $'string\nnumber\nboolean\nobject\nundefined\nundefined'
check we_do_booleans.js $'true\nboolean'
check you_do_1.js $'string\nnumber\nboolean'
check you_do_2.js $'object\nundefined'
check you_do_3.js 'number'

check_fail broken_length_function.js "TypeError: \"Xin chào\".length is not a function"
check_fail broken_null_property.js "TypeError: Cannot read properties of null (reading 'foo')"
check_fail broken_undefined_property.js "TypeError: Cannot read properties of undefined (reading 'foo')"

echo "PASS"
