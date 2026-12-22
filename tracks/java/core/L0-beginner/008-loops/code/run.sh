#!/usr/bin/env bash
# Dich va chay bai 008; kiem tra loi vong lap vo han (thieu i++).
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
javac -d "$out" SumLoop.java Countdown.java TimesTable.java Factorial.java EvenSum.java BreakDemo.java InfiniteWhile.java
ls "$out"

check() {
    local file="$1"; shift
    local expected="$1"; shift
    local actual
    actual="$(java -cp "$out" "$file")"
    echo "$actual"
    [[ "$actual" == "$expected" ]] || { echo "FAIL: $file expected '$expected' got '$actual'" >&2; exit 1; }
}

echo "== 3. Chay SumLoop.java =="
check SumLoop "Tổng từ 1 đến 5 là 15"

echo "== 4. Chay Countdown.java =="
expected_countdown=$'5\n4\n3\n2\n1\nKết thúc!'
check Countdown "$expected_countdown"

echo "== 5. Chay TimesTable.java =="
expected_times=$'5 x 1 = 5\n5 x 2 = 10\n5 x 3 = 15\n5 x 4 = 20\n5 x 5 = 25\n5 x 6 = 30\n5 x 7 = 35\n5 x 8 = 40\n5 x 9 = 45\n5 x 10 = 50'
check TimesTable "$expected_times"

echo "== 6. Chay Factorial.java =="
check Factorial "Giai thừa của 5 là 120"

echo "== 7. Chay EvenSum.java =="
check EvenSum "Tổng số chẵn từ 2 đến 10 là 30"

echo "== 8. Chay BreakDemo.java =="
expected_break=$'1\n2\n3\n4\n5\n6'
check BreakDemo "$expected_break"

echo "== 9. Loi hay gap: vong lap while vo han (InfiniteWhile) =="
# Chay voi timeout 2 giay; neu van chay thi loi vo han.
if timeout 2 java -cp "$out" InfiniteWhile > /dev/null 2>&1; then
    echo "FAIL: InfiniteWhile should not terminate (infinite loop)" >&2
    exit 1
else
    echo "InfiniteWhile bi loi vo han nhu mong doi (timeout)"
fi

echo "PASS"
