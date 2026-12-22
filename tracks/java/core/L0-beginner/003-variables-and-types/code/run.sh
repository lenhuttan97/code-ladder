#!/usr/bin/env bash
# Dich va chay bai 003; kiem tra loi bien final duoc gan lai.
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
javac -d "$out" SumTwo.java CirclePerimeter.java VatDisplay.java BoolDisplay.java Clock.java PercentHour.java
ls "$out"

check() {
    local file="$1"; shift
    local expected="$1"; shift
    local actual
    actual="$(java -cp "$out" "$file")"
    echo "$actual"
    [[ "$actual" == "$expected" ]] || { echo "FAIL: $file expected '$expected' got '$actual'" >&2; exit 1; }
}

echo "== 3. Chay SumTwo.java (tong) =="
check SumTwo "10"

echo "== 4. Chay CirclePerimeter.java (chu vi) =="
check CirclePerimeter "31.400000000000002"

echo "== 5. Chay VatDisplay.java (final VAT) =="
check VatDisplay "0.1"

echo "== 6. Chay BoolDisplay.java (boolean) =="
check BoolDisplay "Đã đậu: true"

echo "== 7. Loi hay gap: gan lai bien final (FinalReassign) =="
broken="$(javac -d "$out" FinalReassign.java 2>&1)" || true
echo "$broken"
echo "$broken" | grep -q "cannot assign a value to final variable" || { echo "FAIL: FinalReassign should report final variable error" >&2; exit 1; }

echo "== 8. Chay Clock.java va PercentHour.java =="
check Clock "Giờ hiện tại là 11:59"
check PercentHour $'Phần trăm giờ đã qua (số nguyên): 98\nPhần trăm giờ đã qua (số thực): 98.33333333333333'

echo "PASS"
