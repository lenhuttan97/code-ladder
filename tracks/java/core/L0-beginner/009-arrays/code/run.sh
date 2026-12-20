#!/usr/bin/env bash
# Dich va chay bai 009; kiem tra loi chi so ngoai pham vi.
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
javac -d "$out" MaxArray.java SortArray.java ArraySum.java CopyArray.java ReversePrint.java SearchArray.java IndexOutOfBounds.java
ls "$out"

check() {
    local file="$1"; shift
    local expected="$1"; shift
    local actual
    actual="$(java -cp "$out" "$file")"
    echo "$actual"
    [[ "$actual" == "$expected" ]] || { echo "FAIL: $file expected '$expected' got '$actual'" >&2; exit 1; }
}

echo "== 3. Chay MaxArray.java =="
check MaxArray "Điểm cao nhất: 90"

echo "== 4. Chay SortArray.java =="
check SortArray "[10, 30, 50]"

echo "== 5. Chay ArraySum.java =="
check ArraySum "Tổng: 50"

echo "== 6. Chay CopyArray.java =="
check CopyArray "[1, 2, 3]"

echo "== 7. Chay ReversePrint.java =="
expected_reverse=$'50\n40\n30\n20\n10'
check ReversePrint "$expected_reverse"

echo "== 8. Chay SearchArray.java =="
check SearchArray "true"

echo "== 9. Loi hay gap: chi so ngoai pham vi (IndexOutOfBounds) =="
broken="$(java -cp "$out" IndexOutOfBounds 2>&1)" || true
echo "$broken"
echo "$broken" | grep -q "ArrayIndexOutOfBoundsException" || { echo "FAIL: IndexOutOfBounds should report exception" >&2; exit 1; }

echo "PASS"
