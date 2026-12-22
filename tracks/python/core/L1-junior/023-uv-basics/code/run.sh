#!/usr/bin/env bash
# custom: creates a uv project in a temporary folder; no network needed.
set -euo pipefail
cd "$(dirname "$0")"
here="$PWD"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
export UV_OFFLINE=1 UV_PYTHON_DOWNLOADS=never

fail() { echo "FAIL: $1" >&2; exit 1; }

out="$(python3 you_do_4_read_toml.py)"
[[ "$out" == "$(cat you_do_4_read_toml.expected)" ]] || fail "you_do_4: $out"

cd "$tmp"
if out="$(uv add httpx 2>&1)"; then fail "uv add outside a project should fail"; fi
grep -qF 'No `pyproject.toml` found in current directory or any parent directory' <<<"$out" || fail "$out"

uv init --quiet --no-package --vcs none shop
cd shop
for file in pyproject.toml .python-version main.py; do
  [[ -f "$file" ]] || fail "missing $file"
done
grep -qF 'dependencies = []' pyproject.toml || fail "dependencies"
[[ "$(uv run --quiet main.py)" == "Hello from shop!" ]] || fail "uv run"
[[ -d .venv && -f uv.lock ]] || fail "uv run should create .venv and uv.lock"

rm -r .venv
cp "$here/you_do_1_main.py" main.py
[[ "$(uv run --quiet main.py)" == "Xin chào từ uv" ]] || fail "you_do_1 after removing .venv"

echo "PASS"
