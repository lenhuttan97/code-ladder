#!/usr/bin/env bash
# Dich va chay bai 005; kiem tra loi gan trong if.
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
javac -d "$out" DiscountCalc.java Remainder.java Average.java IsEven.java CanVote.java CanEnter.java
ls "$out"

check() {
    local file="$1"; shift
    local expected="$1"; shift
    local actual
    actual="$(java -cp "$out" "$file")"
    echo "$actual"
    [[ "$actual" == "$expected" ]] || { echo "FAIL: $file expected '$expected' got '$actual'" >&2; exit 1; }
}

echo "== 3. Chay DiscountCalc.java =="
expected_discount=$'Tiền giảm: 20000\nGiá sau giảm: 80000'
check DiscountCalc "$expected_discount"

echo "== 4. Chay Remainder.java =="
check Remainder "2 giờ 5 phút"

echo "== 5. Chay Average.java =="
check Average "8.0"

echo "== 6. Chay IsEven.java =="
check IsEven "false"

echo "== 7. Chay CanVote.java =="
check CanVote "false"

echo "== 8. Chay CanEnter.java =="
check CanEnter "false"

echo "== 9. Loi hay gap: gan trong if (AssignInIf) =="
broken="$(javac -d "$out" AssignInIf.java 2>&1)" || true
echo "$broken"
echo "$broken" | grep -q "incompatible types: int cannot be converted to boolean" || { echo "FAIL: AssignInIf should report type error" >&2; exit 1; }

echo "PASS"
