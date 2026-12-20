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

echo "== 1. demo.sql: tao bang, chen, chon =="
check demo.sql expected/demo.txt

echo "== 2. we_do.sql: chu trong da dien =="
check we_do.sql expected/we_do.txt

echo "== 3. you_do_1.sql: bang mon_hoc =="
check you_do_1.sql expected/you_do_1.txt

echo "== 4. you_do_2.sql: bang san_pham =="
check you_do_2.sql expected/you_do_2.txt

echo "== 5. you_do_3.sql: bang nhan_vien =="
check you_do_3.sql expected/you_do_3.txt

echo "== 6. Loi: ten cot trung nhau =="
check_fail broken_duplicate_col.sql "duplicate column name: ma"

echo "== 7. Loi: chen NULL vao cot NOT NULL =="
check_fail broken_notnull.sql "NOT NULL constraint failed: sinh_vien.ten"

echo "== 8. Kiem tra so luong fence trong lesson.md =="
fence_count="$(grep -c '^```' ../lesson.md)"
[[ $((fence_count % 2)) -eq 0 ]] || { echo "FAIL: lesson.md has odd number of fences ($fence_count)" >&2; exit 1; }

echo "== extra. broken_dup_pk.sql va misconception_typing.sql =="
check_fail broken_dup_pk.sql "UNIQUE constraint failed: sinh_vien.ma"
check misconception_typing.sql expected/misconception_typing.txt

echo "PASS"
