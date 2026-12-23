#!/usr/bin/env bash
# snapj.sh <code dir>...: record output of every .java file
for d in "$@"; do cd "$d"; mkdir -p expected; for f in *.java; do n=${f%.java}; (java -XX:-UsePerfData $f > expected/$n.txt 2>&1; s=$?; case $n in Broken*) [ $s -ne 0 ] || echo "SHOULD FAIL $f";; *) [ $s -eq 0 ] || echo "EXIT $s $f";; esac) & done; wait
for f in expected/*.txt; do echo "--- $f"; cat $f; done; cd - > /dev/null; done
