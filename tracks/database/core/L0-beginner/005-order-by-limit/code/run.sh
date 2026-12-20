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

echo "== 1. demo.sql: ORDER BY ASC/DESC, LIMIT, OFFSET =="
check demo.sql expected/demo.txt

echo "== 2. we_do.sql: chu trong da dien =="
check we_do.sql expected/we_do.txt

echo "== 3. you_do_1.sql: sap xep theo tac_gia =="
check you_do_1.sql expected/you_do_1.txt

echo "== 4. you_do_2.sql: TOP 5 sach dat nhat =="
check you_do_2.sql expected/you_do_2.txt

echo "== 5. you_do_3.sql: sap xep theo nam xuat ban =="
check you_do_3.sql expected/you_do_3.txt

echo "== 6. Loi: ORDER BY cot NULL xep dau =="
out="$(python3 run_sql.py broken_order_null.sql)"
echo "$out"
first_data="$(echo "$out" | grep ' | ' | head -n1)"
[[ "$first_data" == "4 |"* ]] || { echo "FAIL: broken_order_null expected NULL row first, got '$first_data'" >&2; exit 1; }

echo "== 7. Hieu lam: LIMIT 2 OFFSET 2 bo qua 2 hang dau =="
out="$(python3 run_sql.py misconception_offset.sql)"
echo "$out"
# OFFSET 2 bo qua 2 hang re nhat, lay 2 hang tiep theo (ma 2 va ma 1), khong lay ma 4 va ma 3
echo "$out" | grep -qF "2 | Cơ sở dữ liệu |" || { echo "FAIL: misconception_offset should return ma 2 after OFFSET 2" >&2; exit 1; }
echo "$out" | grep -qF "4 | Dế Mười Phiêu Ký |" && { echo "FAIL: misconception_offset should skip ma 4 (OFFSET 2)" >&2; exit 1; }

echo "== 8. Kiem tra so luong fence trong lesson.md =="
fence_count="$(grep -c '^```' ../lesson.md)"
[[ $((fence_count % 2)) -eq 0 ]] || { echo "FAIL: lesson.md has odd number of fences ($fence_count)" >&2; exit 1; }

echo "PASS"
