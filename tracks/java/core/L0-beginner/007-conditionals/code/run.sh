#!/usr/bin/env bash
# Dich va chay bai 007; kiem tra loi switch thieu break.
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
javac -d "$out" Grade.java OddEven.java CanVote.java GradeSwitch.java Max.java Ticket.java SwitchFallthrough.java
ls "$out"

check() {
    local file="$1"; shift
    local expected="$1"; shift
    local actual
    actual="$(java -cp "$out" "$file")"
    echo "$actual"
    [[ "$actual" == "$expected" ]] || { echo "FAIL: $file expected '$expected' got '$actual'" >&2; exit 1; }
}

echo "== 3. Chay Grade.java =="
check Grade "Xếp loại: Trung bình"

echo "== 4. Chay OddEven.java =="
check OddEven "Lẻ"

echo "== 5. Chay CanVote.java =="
check CanVote "Đủ tuổi"

echo "== 6. Chay GradeSwitch.java =="
check GradeSwitch "Thứ tư"

echo "== 7. Chay Max.java =="
check Max "7"

echo "== 8. Chay Ticket.java =="
check Ticket "Không được vào"

echo "== 9. Lỗi hay gặp: switch thiếu break (SwitchFallthrough) =="
fall="$(java -cp "$out" SwitchFallthrough)"
echo "$fall"
[[ "$fall" == $'Thứ tư\nThứ năm' ]] || { echo "FAIL: SwitchFallthrough should fall through" >&2; exit 1; }

echo "PASS"
