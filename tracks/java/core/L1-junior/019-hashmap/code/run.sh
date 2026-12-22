#!/usr/bin/env bash
# HashMap demo: word count in Java/Python/Node.js, a broken key and its fix.
set -euo pipefail
cd "$(dirname "$0")"
out="$(mktemp -d)"
trap 'rm -rf "$out"' EXIT

check() { # name actual expected
  [[ "$2" == "$3" ]] || { echo "FAIL: $1" >&2; echo "actual:   $2" >&2; echo "expected: $3" >&2; exit 1; }
}

echo "== 1. Dem tu: Java, Python, Node.js =="
javac -d "$out" WordCount.java BrokenKey.java FixedKey.java
expected=$'and=2\nbird=1\ncat=1\ndog=1\nthe=3'
java_out="$(java -cp "$out" WordCount)"
py_out="$(python3 word_count.py)"
js_out="$(node wordCount.js)"
echo "$java_out"
check "java word count" "$java_out" "$expected"
check "python word count" "$py_out" "$expected"
check "node word count" "$js_out" "$expected"
echo "Java, Python, Node.js: ket qua giong nhau"

echo "== 2. Key khong co equals/hashCode (sai) =="
broken="$(java -cp "$out" BrokenKey)"
echo "$broken"
check "broken key" "$broken" $'get(new Point(1, 2)) = null\nsau khi sua key = null'

echo "== 3. Key la record (dung) =="
fixed="$(java -cp "$out" FixedKey)"
echo "$fixed"
check "fixed key" "$fixed" "get(new Point(1, 2)) = A"

echo "== 4. Bai We Do va You Do =="
javac -d "$out" StockReport.java YouDoCapitals.java YouDoGroup.java YouDoMostCommon.java
check "stock report" "$(java -cp "$out" StockReport)" $'Thiếu thước\nThiếu vở\n{bút=6, vở=2}'
check "capitals" "$(java -cp "$out" YouDoCapitals)" $'Hà Nội\nkhông rõ'
check "group" "$(java -cp "$out" YouDoGroup)" "{L=[Lan, Linh], M=[Minh]}"
check "most common" "$(java -cp "$out" YouDoMostCommon)" "a=3"

echo "PASS"
