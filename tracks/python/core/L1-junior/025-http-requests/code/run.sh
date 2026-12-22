#!/usr/bin/env bash
# custom: starts the local API on a free port and runs the clients with httpx.
set -euo pipefail
cd "$(dirname "$0")"
tmp="$(mktemp -d)"
server=""
trap '[[ -n "$server" ]] && kill "$server" 2>/dev/null; rm -rf "$tmp"' EXIT
cp ./*.py ./*.expected "$tmp"
cd "$tmp"

port="$(python3 -c 'import socket; s = socket.socket(); s.bind(("127.0.0.1", 0)); print(s.getsockname()[1])')"
sed -i "s/8025/$port/g" ./*.py

python3 fake_api.py >server.log &
server=$!
for _ in $(seq 50); do
  (exec 3<>"/dev/tcp/127.0.0.1/$port") 2>/dev/null && break
  sleep 0.1
done

for expected_file in *.expected; do
  name="${expected_file%.expected}"
  expected="$(cat "$expected_file")"
  if out="$(uv run --quiet --no-project --with httpx==0.29.0 python "$name.py" 2>&1)"; then
    [[ "$name" != broken_* && "$out" == "$expected" ]] || { echo "FAIL: $name: $out" >&2; exit 1; }
  else
    [[ "$name" == broken_* && $'\n'"$out" == *$'\n'"$expected"* ]] || { echo "FAIL: $name: $out" >&2; exit 1; }
  fi
done

echo "PASS"
