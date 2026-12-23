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
check_fail broken_missing_table '-- ERROR: no such table: missing_table'
check_fail broken_duplicate_table '-- ERROR: table books already exists'
check_fail broken_missing_value '-- ERROR: table books has 3 columns but 2 values were supplied'

out="$(python3 open_db_file.py)"
echo "$out"
[[ "$out" == "(1, 'Lập trình Python', 120000)" ]] || { echo "FAIL: open_db_file.py output mismatch" >&2; exit 1; }

echo "PASS"
