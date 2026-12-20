#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"

check() {
  local file="$1" expected="$2"
  local out
  out="$(python3 "$file")"
  echo "$out"
  [[ "$out" == "$expected" ]] || { echo "FAIL: $file output mismatch" >&2; exit 1; }
}

check next_word.py $'{\'thích\': 3, \'muốn\': 1, \'học\': 1}\nthích\nhọc\nlập\nNone'
check we_do_next_word.py $'tôi thích học lập trình'
check you_do_1.py $'[(\'lập\', 2), (\'tiếng\', 1)]'
check you_do_2.py $'ăn -> phở\ntrình -> không biết\nxin -> không biết'
check you_do_3.py $'thích 3 0.6\nmuốn 1 0.2\nhọc 1 0.2'

out="$(python3 broken_unseen.py 2>&1)" && { echo "FAIL: broken_unseen.py should fail" >&2; exit 1; }
grep -qF "KeyError: 'xin'" <<<"$out" || { echo "FAIL: missing KeyError: $out" >&2; exit 1; }

fences="$(grep -c '^```' ../lesson.md)"
(( fences % 2 == 0 )) || { echo "FAIL: odd number of code fences in lesson.md" >&2; exit 1; }

echo "PASS"
