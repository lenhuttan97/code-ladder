#!/usr/bin/env bash
# image: ladder-llmprod
# Needs the packages in requirements.txt. Runs every example, compares it with expected/<name>.txt, then runs pytest.
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 NO_COLOR=1 COLUMNS=100
shopt -s nullglob

fail() { echo "FAIL: $*" >&2; exit 1; }

for expected in expected/*.txt; do
    name="$(basename "$expected" .txt)"
    if [[ -f "$name.sh" ]]; then file="$name.sh"; tool=bash; else file="$name.py"; tool=python3; fi
    if [[ $name == broken_* ]]; then
        out="$("$tool" "$file" 2>&1)" && fail "$file should fail"
    else
        out="$("$tool" "$file")" || fail "$file exited with an error"
    fi
    out="${out//"$PWD/"/}"
    [[ "$out" == "$(cat "$expected")" ]] || fail "$file: unexpected output: $out"
    echo "ok $file"
done

tests=(test_*.py tests/test_*.py)
if (( ${#tests[@]} )); then
    python3 -m pytest -q -p no:cacheprovider "${tests[@]}" || fail "pytest"
fi

echo "PASS"
