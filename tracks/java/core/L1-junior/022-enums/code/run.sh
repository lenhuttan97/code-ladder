#!/usr/bin/env bash
# Each folder with expected.txt is one example: compile it, run its main class,
# compare the output. broken* must fail with a message containing expected.txt.
# input.txt is fed to stdin; needs.txt lists extra source files to compile.
set -euo pipefail
cd "$(dirname "$0")"
out="$(mktemp -d)"
trap 'rm -rf "$out"' EXIT

fail() { echo "FAIL: $*" >&2; exit 1; }

run_example() {
  local dir="$1" classes="$out/$1" input=/dev/null extra=() main
  [[ -f "$dir/input.txt" ]] && input="$dir/input.txt"
  [[ -f "$dir/needs.txt" ]] && read -ra extra <"$dir/needs.txt"
  main="$(basename "$(grep -l 'static void main' "$dir"/*.java)" .java)"
  javac -Xlint:-options -d "$classes" "$dir"/*.java "${extra[@]}" && java -cp "$classes" "$main" <"$input"
}

check_example() {
  local dir="$1" expected actual
  expected="$(cat "$dir/expected.txt")"
  if [[ "$dir" == broken* ]]; then
    actual="$(run_example "$dir" 2>&1)" && fail "$dir must fail"
    [[ "$actual" == *"$expected"* ]] || fail "$dir: $actual"
  else
    actual="$(run_example "$dir")" || fail "$dir does not run"
    [[ "$actual" == "$expected" ]] || fail "$dir: $actual"
  fi
}

export out
export -f fail run_example check_example
printf '%s\n' */expected.txt | xargs -n 1 dirname | xargs -P 4 -I{} bash -c 'set -euo pipefail; check_example "$1"' _ {}

echo "PASS"
