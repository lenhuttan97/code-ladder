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

echo "== 1. demo.sql: WHERE phep so sanh, AND/OR, LIKE, IN, IS NULL =="
check demo.sql expected/demo.txt

echo "== 2. we_do.sql: chu trong da dien =="
check we_do.sql expected/we_do.txt

echo "== 3. you_do_1.sql: sach loai Tin hoc =="
check you_do_1.sql expected/you_do_1.txt

echo "== 4. you_do_2.sql: tac_gia hoac gia > 120000 =="
check you_do_2.sql expected/you_do_2.txt

echo "== 5. you_do_3.sql: sach chua co nam xuat ban =="
check you_do_3.sql expected/you_do_3.txt

echo "== 6. Loi: WHERE cot = NULL khong tra hang nao =="
out="$(python3 run_sql.py broken_equals_null.sql)"
echo "$out"
# Output should contain only the header line, no data rows (no ' | ' separator)
echo "$out" | grep -q ' | ' && { echo "FAIL: broken_equals_null should have no data rows" >&2; exit 1; }

echo "== 7. Hieu lam: LIKE khong phan biet hoa thuong ASCII =="
out="$(python3 run_sql.py misconception_like.sql)"
echo "$out"
echo "$out" | grep -q "1 | Lập trình Python" || { echo "FAIL: misconception_like should return Lập trình Python" >&2; exit 1; }

echo "== 8. Kiem tra so luong fence trong lesson.md =="
fence_count="$(grep -c '^```' ../lesson.md)"
[[ $((fence_count % 2)) -eq 0 ]] || { echo "FAIL: lesson.md has odd number of fences ($fence_count)" >&2; exit 1; }

echo "PASS"
