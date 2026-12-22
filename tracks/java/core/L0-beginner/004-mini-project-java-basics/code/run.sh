#!/usr/bin/env bash
# Dich va chay chuong trinh chinh Invoice.java va 4 bai tap You Do.
set -euo pipefail
cd "$(dirname "$0")"
export LC_ALL=C.UTF-8  # java prints UTF-8 even when the caller locale is C/POSIX

echo "== 1. Kiem tra phien ban JDK =="
java_version="$(java -version 2>&1 | head -n 1)"
javac_version="$(javac -version 2>&1)"
echo "$java_version"
echo "$javac_version"
major="$(echo "$java_version" | grep -oE '[0-9]+' | head -n1)"
[[ "$major" -ge 21 ]] || { echo "FAIL: java major version $major < 21: $java_version" >&2; exit 1; }
javac_major="$(echo "$javac_version" | grep -oE '[0-9]+' | head -n1)"
[[ "$javac_major" -ge 21 ]] || { echo "FAIL: javac major version $javac_major < 21: $javac_version" >&2; exit 1; }

out="$(mktemp -d)"
trap 'rm -rf "$out"' EXIT

echo "== 2. Dich tat ca chuong trinh =="
javac -d "$out" Invoice.java CircleArea.java Salary.java Discount.java Average.java Invoice2.java
ls "$out"

check() {
    local file="$1"; shift
    local expected="$1"; shift
    local actual
    actual="$(java -cp "$out" "$file")"
    echo "$actual"
    [[ "$actual" == "$expected" ]] || { echo "FAIL: $file expected '$expected' got '$actual'" >&2; exit 1; }
}

echo "== 3. Chay Invoice.java =="
expected_invoice=$'Tiền sách: 120000.0\nTiền bút: 15000.0\nTổng tiền hàng: 135000.0\nThuế VAT: 10800.0\nTiền phải trả: 145800.0'
check Invoice "$expected_invoice"

echo "== 4. Chay CircleArea.java =="
expected_circle=$'Chu vi: 43.96\nDiện tích: 153.86'
check CircleArea "$expected_circle"

echo "== 5. Chay Salary.java =="
check Salary "Tổng lương: 5500000.0"

echo "== 6. Chay Discount.java =="
check Discount "Giá sau giảm: 80000.0"

echo "== 7. Chay Average.java =="
check Average "Trung bình: 20.0"

echo "== 8. Chay Invoice2.java =="
check Invoice2 $'Tổng tiền hàng: 165000.0\nTiền phải trả: 178200.0'

echo "PASS"
