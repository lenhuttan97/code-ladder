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

echo "== 4. you_do_2.sql: khach hang chon ten, tuoi =="
check you_do_2.sql expected/you_do_2.txt

echo "== 5. you_do_3.sql: san pham gia REAL =="
check you_do_3.sql expected/you_do_3.txt

echo "== 6. Loi: bang khong ton tai =="
check_fail broken_khong_ton_tai.sql "no such table: khong_ton_tai"

echo "== 7. Loi: tao bang trung ten =="
check_fail broken_trung_ten.sql "table sach already exists"

echo "== 8. Loi: chen sai so cot =="
check_fail broken_sai_cot.sql "table sach has 3 columns but 2 values were supplied"

echo "== 9. open_db_file.py: mo file .db, dong, mo lai, du lieu van con =="
out="$(python3 open_db_file.py)"
echo "$out"
[[ "$out" == "1 | Lap trinh Python | 120000" ]] || { echo "FAIL: open_db_file.py expected persistence output" >&2; exit 1; }

echo "== 10. Kiem tra so luong fence trong lesson.md =="
fence_count="$(grep -c '^```' ../lesson.md)"
[[ $((fence_count % 2)) -eq 0 ]] || { echo "FAIL: lesson.md has odd number of fences ($fence_count)" >&2; exit 1; }

echo "PASS"
