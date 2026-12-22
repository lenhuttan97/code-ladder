#!/usr/bin/env bash
# Kiem tra cai dat JDK, dich va chay Hello.java (kiem tra cai dat).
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

echo "== 2. Dich Hello.java va chay =="
javac -d "$out" Hello.java
java -cp "$out" Hello | grep -q "Cài đặt JDK thành công!" || { echo "FAIL: Hello output missing" >&2; exit 1; }

echo "== 3. Dich va chay PersonInfo, HelloName, Sum, Circle =="
javac -d "$out" PersonInfo.java HelloName.java Sum.java Circle.java
check() {
    local actual
    actual="$(java -cp "$out" "$1")"
    echo "$actual"
    [[ "$actual" == "$2" ]] || { echo "FAIL: $1 expected '$2' got '$actual'" >&2; exit 1; }
}
check PersonInfo "Tên: An, tuổi: 15"
check HelloName "Chào bạn, An!"
check Sum "10"
check Circle "31.400000000000002"

echo "PASS"
