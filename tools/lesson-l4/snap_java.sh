#!/usr/bin/env bash
# snap_java.sh <code dir> <Name>...: compile, then record real output
cd "$1"; shift; mkdir -p expected; o=$(mktemp -d); export LC_ALL=C.UTF-8
javac -Xlint:all,-serial -d $o ./*.java || exit 1
for n in "$@"; do fl="$(sed -n '1s#^// Run with: java \(-.*\) [^ ]*$#\1#p' "$n.java")"
case $n in Broken*) java $fl -cp $o $n 2>&1 | grep -vP '^\tat ' > expected/$n.txt;; *) java $fl -cp $o $n > expected/$n.txt || echo "EXIT $n";; esac; echo "--- $n"; cat expected/$n.txt; done
for t in *Test.java; do [ -f $t ] && java -ea -cp $o ${t%.java}; done; rm -rf $o
