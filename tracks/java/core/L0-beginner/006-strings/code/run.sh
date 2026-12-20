#!/usr/bin/env bash
# Dich va chay bai 006; kiem tra loi so sanh chuoi bang ==.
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
javac -d "$out" StudentInfo.java MiddleName.java Greeting.java Initials.java Compare.java Format.java StringEquals.java StringEqualsBroken.java
ls "$out"

check() {
    local file="$1"; shift
    local expected="$1"; shift
    local actual
    actual="$(java -cp "$out" "$file")"
    echo "$actual"
    [[ "$actual" == "$expected" ]] || { echo "FAIL: $file expected '$expected' got '$actual'" >&2; exit 1; }
}

echo "== 3. Chay StudentInfo.java =="
expected_student=$'Họ: Nguyễn\nTên đệm và tên: Văn An\nTuổi: 15'
check StudentInfo "$expected_student"

echo "== 4. Chay MiddleName.java =="
check MiddleName "Thị"

echo "== 5. Chay Greeting.java =="
check Greeting "Xin chào, Tan!"

echo "== 6. Chay Initials.java =="
check Initials "NVA"

echo "== 7. Chay Compare.java =="
check Compare "true"

echo "== 8. Chay Format.java =="
check Format "Ngày: 20, tháng: 12, năm: 2026"

echo "== 9. Vi du: chuoi pool va doi tuong moi (StringEquals) =="
expected_pool=$'true\nfalse'
check StringEquals "$expected_pool"

echo "== 10. Loi hay gap: so sanh chuoi bang == (StringEqualsBroken) =="
broken="$(java -cp "$out" StringEqualsBroken)"
echo "$broken"
[[ "$broken" == "false" ]] || { echo "FAIL: StringEqualsBroken should print false" >&2; exit 1; }

echo "PASS"
