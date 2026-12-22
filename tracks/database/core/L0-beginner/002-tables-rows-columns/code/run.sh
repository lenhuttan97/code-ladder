#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"

check() {
    local name="$1" out
    out="$(python3 run_sql.py "$name.sql")"
    echo "$out"
    [[ "$out" == "$(cat "expected/$name.txt")" ]] || { echo "FAIL: $name.sql output mismatch" >&2; exit 1; }
}

check_fail() {
    local name="$1" pattern="$2" out
    if out="$(python3 run_sql.py "$name.sql" 2>&1)"; then
        echo "FAIL: $name.sql should fail" >&2; exit 1
    fi
    echo "$out"
    grep -qF -- "$pattern" <<<"$out" || { echo "FAIL: $name.sql missing '$pattern': $out" >&2; exit 1; }
}

check demo
check we_do
check you_do_1
check you_do_2
check you_do_3
check_fail broken_notnull '-- ERROR: NOT NULL constraint failed: sinh_vien.ten'
check_fail broken_dup_pk '-- ERROR: UNIQUE constraint failed: sinh_vien.ma'
check_fail broken_duplicate_col '-- ERROR: duplicate column name: ma'
check misconception_typing

echo "PASS"
