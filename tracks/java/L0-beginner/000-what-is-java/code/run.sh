#!/usr/bin/env bash
# Demo how Java compiles and runs:
#   1. javac -> bytecode, java -> JVM runs it ("write once, run anywhere")
#   2. java Hello.java: compile in memory and run (JDK 11+, JEP 330)
#   3. the same bytecode, interpreter only (-Xint) vs interpreter + JIT
set -euo pipefail
cd "$(dirname "$0")"
out="$(mktemp -d)"
trap 'rm -rf "$out"' EXIT

echo "== 1. javac: Hello.java -> Hello.class =="
javac -d "$out" Hello.java JitDemo.java
ls "$out"
magic="$(od -An -tx1 -N4 "$out/Hello.class" | tr -d ' \n')"
echo "4 byte dau cua Hello.class: $magic"
[[ "$magic" == "cafebabe" ]] || { echo "FAIL: magic=$magic" >&2; exit 1; }

echo "== Bytecode (javap -c) =="
javap -c -cp "$out" Hello | head -n 12

echo "== java: JVM chay bytecode =="
result="$(java -cp "$out" Hello)"
echo "$result"
grep -q "Xin chao tu JVM!" <<<"$result" || { echo "FAIL: greeting missing" >&2; exit 1; }

echo "== 2. java Hello.java: dich trong bo nho roi chay =="
source_result="$(java Hello.java)"
echo "$source_result"
[[ "$source_result" == "$result" ]] || { echo "FAIL: source launch differs" >&2; exit 1; }

echo "== 3. Cung bytecode: chi thong dich (-Xint) vs co JIT =="
interp="$(java -Xint -cp "$out" JitDemo)"
jit="$(java -cp "$out" JitDemo)"
echo "-Xint : $(tr '\n' ' ' <<<"$interp")"
echo "JIT   : $(tr '\n' ' ' <<<"$jit")"
[[ "$(head -n1 <<<"$interp")" == "$(head -n1 <<<"$jit")" ]] || { echo "FAIL: results differ" >&2; exit 1; }

echo "PASS"
