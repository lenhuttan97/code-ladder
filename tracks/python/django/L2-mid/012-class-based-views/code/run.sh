#!/usr/bin/env bash
# Needs the packages in requirements.txt. Runs the examples, checks migrations, then runs the Django tests.
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 NO_COLOR=1
shopt -s nullglob

fail() { echo "FAIL: $*" >&2; exit 1; }

for expected in expected/*.txt; do
    name="$(basename "$expected" .txt)"
    out="$(python3 "$name.py")" || fail "$name.py exited with an error"
    [[ "$out" == "$(cat "$expected")" ]] || fail "$name.py: unexpected output: $out"
    echo "ok $name.py"
done

python3 manage.py makemigrations --check --dry-run > /dev/null || fail "a migration is missing"
python3 manage.py test -v 0 || fail "tests"

echo "PASS"
