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

check_fail() {
  local file="$1" pattern="$2"
  local out
  if out="$(python3 "$file" 2>&1)"; then
    echo "FAIL: $file should fail" >&2
    exit 1
  fi
  grep -qF "$pattern" <<<"$out" || { echo "FAIL: $file missing '$pattern': $out" >&2; exit 1; }
}

check lists_demo.py $'Điểm: [8, 9, 10]\nSố môn: 3\nMôn đầu: 8\nHai môn cuối: [9, 10]\nCó điểm 9 không? True\nSau khi sửa: [6, 9, 10]'
check we_do_todo.py $'Việc cần làm: [\'học Python\', \'làm bài tập\', \'uống nước\']\nSố việc: 3\nCó học Python không? True'
check you_do_1_access.py $'táo\nxoài\n[\'táo\', \'cam\']\n4\nTrue'
check you_do_2_modify.py $'[1, 2, 3, 4]\n[1, 3, 4]'
check you_do_3_sum.py $'Tổng: 21\nTrung bình: 7.0'
check you_do_4_copy.py $'a sau khi sửa b: [1, 2, 3]\na sau khi sửa c: [1, 2, 3]\nc: [1, 2, 3, 4]'

check_fail broken_index_range.py "IndexError: list index out of range"
check_fail broken_remove_missing.py "ValueError: list.remove(x): x not in list"
check_fail broken_add_int.py "TypeError: can only concatenate list (not \"int\") to list"

echo "PASS"
