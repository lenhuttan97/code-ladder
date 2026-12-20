#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"

check() {
    local file="$1"; shift
    local expected="$1"; shift
    local out
    out="$(python3 run_sql.py "$file")"
    echo "$out"
    [[ "$out" == "$expected" ]] || { echo "FAIL: $file output mismatch" >&2; exit 1; }
}

check_fail() {
    local file="$1"; shift
    local pattern="$1"; shift
    local out
    if out="$(python3 run_sql.py "$file" 2>&1)"; then
        echo "FAIL: $file should fail" >&2; exit 1
    fi
    grep -qF "$pattern" <<<"$out" || { echo "FAIL: $file missing '$pattern': $out" >&2; exit 1; }
}

echo "== 1. demo.sql: chon toan bo, chon cot, DISTINCT, tinh toan =="
check demo.sql $'-- SELECT * FROM san_pham\n1 | Máy tính | 15000000.5 | Điện tử\n2 | Chuột | 250000.0 | Điện tử\n3 | Bàn phím | 450000.0 | Thiết bị\n-- SELECT ten, gia FROM san_pham\nMáy tính | 15000000.5\nChuột | 250000.0\nBàn phím | 450000.0\n-- SELECT loai FROM san_pham\nĐiện tử\nĐiện tử\nThiết bị\n-- SELECT DISTINCT loai FROM san_pham\nĐiện tử\nThiết bị\n-- SELECT gia + 10000 AS gia_moi FROM san_pham\n15010000.5\n260000.0\n460000.0'

echo "== 2. we_do.sql: chu trong da dien =="
check we_do.sql $'-- SELECT * FROM san_pham\n1 | Máy tính | 15000000.5 | Điện tử\n2 | Chuột | 250000.0 | Điện tử\n3 | Bàn phím | 450000.0 | Thiết bị\n-- SELECT ten, gia FROM san_pham\nMáy tính | 15000000.5\nChuột | 250000.0\nBàn phím | 450000.0\n-- SELECT loai FROM san_pham\nĐiện tử\nĐiện tử\nThiết bị\n-- SELECT DISTINCT loai FROM san_pham\nĐiện tử\nThiết bị\n-- SELECT gia + 10000 AS gia_moi FROM san_pham\n15010000.5\n260000.0\n460000.0'

echo "== 3. you_do_1.sql: bang sinh_vien =="
check you_do_1.sql $'-- SELECT * FROM sinh_vien\n1 | Nguyễn Văn A | 8.5\n2 | Trần Thị B | 9.0\n-- SELECT ten, diem FROM sinh_vien\nNguyễn Văn A | 8.5\nTrần Thị B | 9.0'

echo "== 4. you_do_2.sql: bang don_hang, DISTINCT =="
check you_do_2.sql $'-- SELECT * FROM don_hang\n1 | Nguyễn Văn A | 1200000.0\n2 | Trần Thị B | 850000.0\n3 | Nguyễn Văn A | 400000.0\n-- SELECT DISTINCT khach_hang FROM don_hang\nNguyễn Văn A\nTrần Thị B'

echo "== 5. you_do_3.sql: tinh toan gia * 2 =="
check you_do_3.sql $'-- SELECT ma, ten, gia * 2 AS gia_nhan FROM san_pham\n1 | Máy tính | 30000001.0\n2 | Chuột | 500000.0'

echo "== 6. Loi: chon cot khong ton tai =="
check_fail broken_no_column.sql "no such column: ten_khong_ton_tai"

echo "== 7. Loi: sai cu phap lenh =="
check_fail broken_syntax.sql 'near "SELCET": syntax error'

echo "PASS"
