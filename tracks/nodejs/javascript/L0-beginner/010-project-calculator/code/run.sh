#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"

check() {
  local file="$1"; shift
  local args=()
  while [ "$#" -gt 1 ]; do
    args+=("$1"); shift
  done
  local expected="$1"
  local out
  out="$(node "$file" "${args[@]}")"
  echo "$out"
  [[ "$out" == "$expected" ]] || { echo "FAIL: $file ${args[*]} expected '$expected' got '$out'" >&2; exit 1; }
}

echo "== 1. calc 6 + 3 =="
check calc.js 6 + 3 'Kết quả: 9'

echo "== 2. calc 10 / 4 =="
check calc.js 10 / 4 'Kết quả: 2.5'

echo "== 3. calc 6 * 3 (phép * phải ngoác) =="
check calc.js 6 '*' 3 'Kết quả: 18'

echo "== 4. calc 10 / 0 (chia cho 0) =="
check calc.js 10 / 0 'Lỗi: chia cho 0'

echo "== 5. calc abc + 2 (khong phai so) =="
check calc.js abc + 2 'Lỗi: đối số không phải số'

echo "== 6. calc khong truyen doi so =="
out="$(node calc.js)"
echo "$out"
[[ "$out" == 'Lỗi: cần 3 đối số (số phép_tính số), ví dụ: node calc.js 6 + 3' ]] || { echo "FAIL: no-argument message mismatch: $out" >&2; exit 1; }

echo "== 7. we_do_calc 10 / 4 =="
check we_do_calc.js 10 / 4 'Kết quả: 2.5'

echo "== 8. you_do_1 2 ^ 5 (lu thua) =="
check you_do_1.js 2 '^' 5 'Kết quả: 32'

echo "== 9. you_do_2 6 + 3 (dinh dang) =="
check you_do_2.js 6 + 3 '6 + 3 = 9'

echo "== 10. you_do_3 10 % 3 (chia lay du) =="
check you_do_3.js 10 % 3 'Kết quả: 1'

echo "== 11. you_do_4 6 + 3 (kiem tra so) =="
check you_do_4.js 6 + 3 'Kết quả: 9'

echo "== 12. broken_div0: chia cho 0 khong kiem tra tra ve Infinity =="
out="$(node broken_div0.js)"
echo "$out"
[[ "$out" == "10 / 0 = Infinity" ]] || { echo "FAIL: broken_div0 expected '10 / 0 = Infinity' got '$out'" >&2; exit 1; }

echo "== 13. broken_nan: Number('abc') tra ve NaN =="
out="$(node broken_nan.js)"
echo "$out"
[[ "$out" == "NaN" ]] || { echo "FAIL: broken_nan expected 'NaN' got '$out'" >&2; exit 1; }

echo "== 14. broken_missing_args: khong truyen doi so tra ve undefined =="
out="$(node broken_missing_args.js)"
echo "$out"
[[ "$out" == "undefined" ]] || { echo "FAIL: broken_missing_args expected 'undefined' got '$out'" >&2; exit 1; }

echo "== 15. quiz_predict: doan output cac cau hoi quiz =="
check quiz_predict.js '' 'Kết quả: 9
Lỗi: chia cho 0
Lỗi: đối số không phải số
Lỗi: cần 3 đối số (số phép_tính số), ví dụ: node calc.js 6 + 3'

echo "== 16. Loi hay gap: phep * trong shell (chay trong thu muc rong co 2 file) =="
calc_abs="$(pwd)/calc.js"
tmpdir="$(mktemp -d)"
trap 'rm -rf "$tmpdir"' EXIT
touch "$tmpdir/a.txt" "$tmpdir/b.txt"
out="$(cd "$tmpdir" && node "$calc_abs" 6 * 3)"
echo "$out"
[[ "$out" == "Lỗi: đối số không phải số" ]] || { echo "FAIL: shell star expected 'Lỗi: đối số không phải số' got '$out'" >&2; exit 1; }

echo "PASS"
