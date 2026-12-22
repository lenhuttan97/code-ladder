#!/usr/bin/env bash
# Run the tests, then compare the output of mypy with expected/. uvx downloads mypy into its own cache.
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1

fail() { echo "FAIL: $*" >&2; exit 1; }
mypy() { uvx -q mypy@2.5.0 --cache-dir=/dev/null "$@" 2>&1 || true; }
check() { [[ "$2" == "$(cat "expected/$1.txt")" ]] || fail "$1: unexpected output: $2"; echo "ok $1"; }

check ratchet "$(python3 ratchet.py)"
check project "$(mypy)"
check default "$(mypy examples/untyped_function.py)"
check untyped_defs "$(mypy --check-untyped-defs examples/untyped_function.py)"
check strict "$(mypy --config-file= --strict shop)"
python3 test_shop.py 2> /dev/null || fail "test_shop.py"
echo "PASS"
