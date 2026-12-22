#!/usr/bin/env bash
# Run every example and compare its output with expected/<name>.txt.
set -euo pipefail
cd "$(dirname "$0")"

fail() { echo "FAIL: $*" >&2; exit 1; }

setup=()
[[ -f setup.sql ]] && setup=(setup.sql)

for file in *.sql; do
    [[ "$file" == setup.sql ]] && continue
    status=0
    out="$(python3 run_sql.py "${setup[@]}" "$file")" || status=$?
    [[ "$out" == "$(cat "expected/${file%.sql}.txt")" ]] || fail "$file: unexpected output: $out"
    if grep -q '^ERROR:' <<< "$out"; then
        [[ "$file" == broken_* ]] || fail "$file must not fail"
        [[ $status -ne 0 ]] || fail "$file must exit non-zero"
    fi
    echo "ok $file"
done

python3 test_transfer.py 2> /dev/null || fail "test_transfer.py"
echo "ok test_transfer.py"
[[ "$(python3 transfer.py)" == "$(cat expected/transfer.txt)" ]] || fail "transfer.py"
echo "ok transfer.py"

echo "PASS"
