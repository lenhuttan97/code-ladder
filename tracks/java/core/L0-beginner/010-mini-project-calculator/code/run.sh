#!/usr/bin/env bash
# Dich va chay bai 010; doc input tu stdin boi run.sh pipe.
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
javac -d "$out" Calculator.java BrokenCalculator.java BrokenEquals.java BrokenHistory.java BrokenParse.java BrokenSwitch.java PowerCalculator.java HistoryAverage.java TokenCount.java ErrorCount.java AddLoop.java
ls "$out"

check() {
    local file="$1"; shift
    local input="$1"; shift
    local expected="$1"; shift
    local actual
    actual="$(printf '%s' "$input" | java -cp "$out" "$file")"
    echo "$actual"
    [[ "$actual" == "$expected" ]] || { echo "FAIL: $file with input '$input' expected '$expected' got '$actual'" >&2; exit 1; }
}

echo "== 3. Chay Calculator.java: nhap nhieu phep tinh roi thoat boi q =="
check Calculator $'5 + 3\n10 / 2\n6 * 7\nq\n' $'Nhập phép tính (vd 5 + 3) hoặc q để thoát: Kết quả: 8.0\nNhập phép tính (vd 5 + 3) hoặc q để thoát: Kết quả: 5.0\nNhập phép tính (vd 5 + 3) hoặc q để thoát: Kết quả: 42.0\nNhập phép tính (vd 5 + 3) hoặc q để thoát: Lịch sử: [8.0, 5.0, 42.0]\nSố phép tính đã thực hiện: 3'

echo "== 4. Chay Calculator.java: chia cho 0 =="
check Calculator $'8 / 0\nq\n' $'Nhập phép tính (vd 5 + 3) hoặc q để thoát: Lỗi: chia cho 0\nNhập phép tính (vd 5 + 3) hoặc q để thoát: Lịch sử: []\nSố phép tính đã thực hiện: 0'

echo "== 5. Chay Calculator.java: phep toan khong ho tro =="
check Calculator $'8 # 3\nq\n' $'Nhập phép tính (vd 5 + 3) hoặc q để thoát: Lỗi: phép toán không hỗ trợ\nNhập phép tính (vd 5 + 3) hoặc q để thoát: Lịch sử: []\nSố phép tính đã thực hiện: 0'

echo "== 6. Chay Calculator.java: nhap sai dinh dang =="
check Calculator $'abc\nq\n' $'Nhập phép tính (vd 5 + 3) hoặc q để thoát: Lỗi: nhập thiếu hoặc sai định dạng (cần: số phép_tính số)\nNhập phép tính (vd 5 + 3) hoặc q để thoát: Lịch sử: []\nSố phép tính đã thực hiện: 0'

echo "== 7. Chay Calculator.java: lich su toi da 5, nhap 6 phep tinh =="
check Calculator $'1 + 1\n2 + 2\n3 + 3\n4 + 4\n5 + 5\n6 + 6\nq\n' $'Nhập phép tính (vd 5 + 3) hoặc q để thoát: Kết quả: 2.0\nNhập phép tính (vd 5 + 3) hoặc q để thoát: Kết quả: 4.0\nNhập phép tính (vd 5 + 3) hoặc q để thoát: Kết quả: 6.0\nNhập phép tính (vd 5 + 3) hoặc q để thoát: Kết quả: 8.0\nNhập phép tính (vd 5 + 3) hoặc q để thoát: Kết quả: 10.0\nNhập phép tính (vd 5 + 3) hoặc q để thoát: Kết quả: 12.0\nNhập phép tính (vd 5 + 3) hoặc q để thoát: Lịch sử: [2.0, 4.0, 6.0, 8.0, 10.0]\nSố phép tính đã thực hiện: 6'

echo "== 8. Loi hay gap: doc sai kieu (nextDouble doc phep toan) =="
broken="$(printf '5 + 3\n' | java -cp "$out" BrokenCalculator 2>&1)" || true
echo "$broken"
echo "$broken" | grep -q "InputMismatchException" || { echo "FAIL: BrokenCalculator should report InputMismatchException" >&2; exit 1; }

echo "== 9. Loi hay gap: so sanh chuoi bang == khong thoat =="
broken="$(printf 'q\n' | java -cp "$out" BrokenEquals 2>&1)" || true
echo "$broken"
echo "$broken" | grep -q "NoSuchElementException" || { echo "FAIL: BrokenEquals should not exit on q" >&2; exit 1; }

echo "== 10. Loi hay gap: luu lich sui qua kich thuoc mang =="
broken="$(printf '1\n2\n3\n4\n5\n6\nq\n' | java -cp "$out" BrokenHistory 2>&1)" || true
echo "$broken"
echo "$broken" | grep -q "ArrayIndexOutOfBoundsException: Index 5 out of bounds for length 5" || { echo "FAIL: BrokenHistory should overflow" >&2; exit 1; }

echo "== 11. Loi hay gap: thieu break trong switch =="
out_switch="$(printf '5 + 3\n' | java -cp "$out" BrokenSwitch 2>&1)"
echo "$out_switch"
[[ "$out_switch" == "Kết quả: 5.0" ]] || { echo "FAIL: BrokenSwitch fall-through expected 'Kết quả: 5.0' got '$out_switch'" >&2; exit 1; }

echo "== 12. Loi hay gap: nhap chu thay cho so (NumberFormatException) =="
broken="$(printf 'abc + 2\n' | java -cp "$out" BrokenParse 2>&1)" || true
echo "$broken"
echo "$broken" | grep -q 'NumberFormatException: For input string: "abc"' || { echo "FAIL: BrokenParse should report NumberFormatException" >&2; exit 1; }

echo "== 13. Chay PowerCalculator.java: phep luu thua ^ bang vong lap for =="
check PowerCalculator $'2 ^ 5\nq\n' "Kết quả: 32"

echo "== 14. Chay HistoryAverage.java: trung binh lich su =="
check HistoryAverage $'5 + 3\n10 / 2\n6 * 7\nq\n' $'Kết quả: 8.0\nKết quả: 5.0\nKết quả: 42.0\nTrung bình lịch sử: 18.333333333333332'

echo "== 15. Chay TokenCount.java: tu choi nhap it hon 3 token =="
check TokenCount $'5\n5 + 3\n10 / 0\nq\n' $'Lỗi: nhập thiếu hoặc sai định dạng (cần: số phép_tính số)\nKết quả: 8.0\nLỗi: chia cho 0\nSố dòng bị từ chối: 1'

echo "== 16. Chay ErrorCount.java: dem so loi =="
check ErrorCount $'5\n10 / 0\n8 # 3\n5 + 3\nq\n' $'Lỗi: nhập thiếu hoặc sai định dạng (cần: số phép_tính số)\nLỗi: chia cho 0\nLỗi: phép toán không hỗ trợ\nKết quả: 8.0\nSố lỗi: 3'

echo "== 17. Chay AddLoop.java: cong don den khi nhap q =="
check AddLoop $'10\n2.5\nq\n' 'Nhập số hoặc q để thoát: Nhập số hoặc q để thoát: Nhập số hoặc q để thoát: Tổng: 12.5'

echo "PASS"
