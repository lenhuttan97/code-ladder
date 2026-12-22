#!/usr/bin/env bash
# Each <name>.expected holds the full output of <name>.js; for broken_*.py it
# holds the start of the error line. <name>.input is fed to stdin.
# <name>.args holds command-line arguments, <name>.flags holds node options.
# Everything runs in a temporary copy, so examples may write files.
set -euo pipefail
cd "$(dirname "$0")"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
cp -r . "$tmp"
cd "$tmp"

while IFS= read -r expected_file; do
  base="${expected_file%.expected}"
  name="$(basename "$base")"
  expected="$(cat "$expected_file")"
  input=/dev/null
  [[ -f "$base.input" ]] && input="$base.input"
  file="$base.js"
  for other in "$base.mjs" "$base.cjs"; do [[ -f "$other" ]] && file="$other"; done
  args=()
  flags=()
  [[ -f "$base.flags" ]] && read -ra flags <"$base.flags"
  [[ -f "$base.args" ]] && read -ra args <"$base.args"
  if [[ "$name" == broken_* ]]; then
    if out="$(node "${flags[@]}" "$file" "${args[@]}" <"$input" 2>&1)"; then
      echo "FAIL: $name should fail" >&2
      exit 1
    fi
    [[ $'\n'"$out" == *$'\n'"$expected"* ]] || { echo "FAIL: $name: $out" >&2; exit 1; }
  else
    out="$(node "${flags[@]}" "$file" "${args[@]}" <"$input")"
    out="${out//$PWD\//}"
    [[ "$out" == "$expected" ]] || { echo "FAIL: $name: $out" >&2; exit 1; }
  fi
done < <(find . -name '*.expected' | sort)

echo "PASS"
