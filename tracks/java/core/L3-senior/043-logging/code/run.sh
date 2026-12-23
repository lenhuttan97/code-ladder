#!/usr/bin/env bash
# image: maven:3-eclipse-temurin-21
# Run every example in parallel and compare its output with expected/<Name>.txt.
# Broken* must fail with exactly the expected message; Measure* only has to finish.
set -euo pipefail
cd "$(dirname "$0")"
unset JAVA_TOOL_OPTIONS
export LC_ALL=C.UTF-8
shopt -s nullglob

fail() { echo "FAIL: $*" >&2; exit 1; }

run() {
    case "$1" in
        *.java) java -XX:-UsePerfData "$1" ;;
        *.sh) bash "$1" ;;
    esac
}

check() {
    local name files status=0 out
    name="$(basename "$1" .txt)"
    files=("$name".*)
    out="$(run "${files[0]}" 2>&1)" || status=$?
    out="${out//"$PWD/"/}"
    [[ "$out" == "$(cat "$1")" ]] || fail "${files[0]}: unexpected output: $out"
    if [[ "${name,,}" == broken* ]]; then
        [[ $status -ne 0 ]] || fail "${files[0]} must fail"
    else
        [[ $status -eq 0 ]] || fail "${files[0]} exited with $status"
    fi
    echo "ok ${files[0]}"
}

pids=()
for expected in expected/*.txt; do
    check "$expected" &
    pids+=($!)
done
for pid in "${pids[@]}"; do wait "$pid"; done

for file in Measure*.java; do
    run "$file" > /dev/null || fail "$file"
    echo "ok $file"
done

echo "PASS"
