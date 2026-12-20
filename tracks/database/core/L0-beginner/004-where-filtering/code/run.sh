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
# Only the header line may be printed: the query runs and returns no rows
[[ "$out" == '-- SELECT * FROM sach WHERE nam_xuat_ban = NULL' ]] || { echo "FAIL: broken_equals_null should print only its header, got: $out" >&2; exit 1; }

echo "== 7. Hieu lam: LIKE khong phan biet hoa thuong ASCII =="
out="$(python3 run_sql.py misconception_like.sql)"
echo "$out"
echo "$out" | grep -q "1 | Lập trình Python" || { echo "FAIL: misconception_like should return Lập trình Python" >&2; exit 1; }

echo "== 8. Kiem tra so luong fence trong lesson.md =="
fence_count="$(grep -c '^```' ../lesson.md)"
[[ $((fence_count % 2)) -eq 0 ]] || { echo "FAIL: lesson.md has odd number of fences ($fence_count)" >&2; exit 1; }

echo "== extra. broken_like_null.sql: = NULL tren cot chuoi cung khong tra hang =="
out="$(python3 run_sql.py broken_like_null.sql)"
echo "$out"
[[ "$out" == '-- SELECT * FROM sach WHERE tac_gia = NULL' ]] || { echo "FAIL: broken_like_null should print only its header, got: $out" >&2; exit 1; }

echo "PASS"
