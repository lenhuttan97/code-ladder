#!/usr/bin/env bash
# GitHub runs the workflow itself; here we check the parts that can run locally.
set -euo pipefail
cd "$(dirname "$0")"

[[ "$(bash exit_codes.sh)" == "$(cat expected/exit_codes.txt)" ]] || { echo "FAIL: exit_codes.sh" >&2; exit 1; }
echo "ok exit_codes.sh"

(cd project && PYTHONDONTWRITEBYTECODE=1 python3 -m unittest 2> /dev/null) || { echo "FAIL: project tests" >&2; exit 1; }
echo "ok project tests"

for file in project/.github/workflows/*.yml; do
    for key in '^on:' '^permissions:' '^jobs:' 'runs-on:' 'timeout-minutes:'; do
        grep -q "$key" "$file" || { echo "FAIL: $file has no $key" >&2; exit 1; }
    done
    if grep -qP '\t' "$file"; then echo "FAIL: $file has a tab" >&2; exit 1; fi
done
echo "ok workflow files"

echo "PASS"
