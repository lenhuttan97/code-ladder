#!/usr/bin/env bash
# Dich va chay tat ca chuong trinh trong bai 002; kiem tra loi hay gap (ko co ham main dung).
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
javac -d "$out" Hello.java TwoLines.java NameCard.java Quote.java Box.java ThreeLines.java BrokenMain.java
ls "$out"

check() {
    local file="$1"; shift
    local expected="$1"; shift
    local actual
    actual="$(java -cp "$out" "$file")"
    echo "$actual"
    [[ "$actual" == "$expected" ]] || { echo "FAIL: $file expected '$expected' got '$actual'" >&2; exit 1; }
}

echo "== 3. Chay Hello.java =="
check Hello "Xin chào, thế giới!"

echo "== 4. Chay TwoLines.java =="
expected_twolines=$'Dòng 1: Chào bạn!\nDòng 2: Tạm biệt!'
check TwoLines "$expected_twolines"

echo "== 5. Chay NameCard.java =="
expected_namecard=$'**********\n*  Tan   *\n**********'
check NameCard "$expected_namecard"

echo "== 6. Chay Quote.java =="
check Quote 'Tôi nói "Xin chào!"'

echo "== 7. Chay Box.java =="
expected_box=$'|Xin|\n|chào|'
check Box "$expected_box"

echo "== 8. Chay ThreeLines.java =="
expected_threelines=$'Dòng 1\nDòng 2\nDòng 3'
check ThreeLines "$expected_threelines"

echo "== 9. Loi hay gap: chay lop khong co ham main dung (BrokenMain) =="
broken="$(java -cp "$out" BrokenMain 2>&1)" || true
echo "$broken"
echo "$broken" | grep -q "Main method not found" || { echo "FAIL: BrokenMain should report missing main method" >&2; exit 1; }

echo "PASS"
