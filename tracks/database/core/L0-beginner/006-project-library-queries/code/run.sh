#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"

check() {
    local file="$1"; shift
    local expected_file="$1"; shift
    local out
    out="$(python3 run_sql.py "$file")"
    echo "$out"
    local expected
    expected="$(cat "$expected_file")"
    [[ "$out" == "$expected" ]] || { echo "FAIL: $file output mismatch (expected $expected_file)" >&2; exit 1; }
}

check_fail() {
    local file="$1"; shift
    local pattern="$1"; shift
    local out
    if out="$(python3 run_sql.py "$file" 2>&1)"; then
        echo "FAIL: $file should fail" >&2; exit 1
    fi
    echo "$out"
    echo "$out" | grep -qF "$pattern" || { echo "FAIL: $file missing '$pattern': $out" >&2; exit 1; }
}

echo "== 1. demo.sql: 5 cau hoi tra cuu thu vien =="
check demo.sql expected/demo.txt

echo "== 2. we_do.sql: chu trong da dien =="
check we_do.sql expected/we_do.txt

echo "== 2b. you_do_1.sql, you_do_2.sql =="
check you_do_1.sql expected/you_do_1.txt
check you_do_2.sql expected/you_do_2.txt

echo "== 3. Loi: WHERE cot = NULL khong tra hang nao (broken_equals_null.sql) =="
out="$(python3 run_sql.py broken_equals_null.sql)"
echo "$out"
# Only the header line may be printed: the query runs and returns no rows
[[ "$out" == '-- SELECT * FROM sach WHERE nam_xuat_ban = NULL' ]] || { echo "FAIL: broken_equals_null should print only its header, got: $out" >&2; exit 1; }

echo "== 4. Loi: LIMIT truoc ORDER BY (broken_clause_order.sql) =="
check_fail broken_clause_order.sql "near \"ORDER\": syntax error"

echo "== 5. Kiem tra so luong fence trong lesson.md =="
fence_count="$(grep -c '^```' ../lesson.md)"
[[ $((fence_count % 2)) -eq 0 ]] || { echo "FAIL: lesson.md has odd number of fences ($fence_count)" >&2; exit 1; }

echo "PASS"
