#!/usr/bin/env bash
# custom: the same script must run outside and inside a virtual environment.
set -euo pipefail
cd "$(dirname "$0")"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT

fail() { echo "FAIL: $1" >&2; exit 1; }

system_python="$(python3 -c 'import sys; print(sys.base_prefix)')/bin/python3"
"$system_python" -m venv --without-pip "$tmp/.venv"
venv_python="$tmp/.venv/bin/python"

out="$("$system_python" where_am_i.py; "$venv_python" where_am_i.py)"
[[ "$out" == "$(cat where_am_i.expected)" ]] || fail "where_am_i: $out"

[[ "$("$system_python" you_do_1_warn.py)" == "Hãy kích hoạt .venv trước" ]] || fail "you_do_1 outside"
[[ "$("$venv_python" you_do_1_warn.py)" == "Đã sẵn sàng" ]] || fail "you_do_1 inside"

for name in you_do_2_parse you_do_3_installed; do
  out="$("$venv_python" "$name.py")"
  [[ "$out" == "$(cat "$name.expected")" ]] || fail "$name: $out"
done

if out="$("$venv_python" broken_not_installed.py 2>&1)"; then fail "broken_not_installed should fail"; fi
[[ "$(tail -n 1 <<<"$out")" == "$(cat broken_not_installed.expected)" ]] || fail "$out"

echo "PASS"
