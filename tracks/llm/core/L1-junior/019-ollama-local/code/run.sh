#!/usr/bin/env bash
# Chạy trên máy (chỉ cần Python). Phần gọi mô hình thật tự bỏ qua nếu Ollama không chạy.
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1

fail() { echo "FAIL: $*" >&2; exit 1; }

for expected in expected/*.txt; do
    name="$(basename "$expected" .txt)"
    if [[ $name == broken_* ]]; then
        out="$(python3 "$name.py" 2>&1)" && fail "$name.py should fail"
    else
        out="$(python3 "$name.py")" || fail "$name.py exited with an error"
    fi
    [[ "$out" == "$(cat "$expected")" ]] || fail "$name.py: unexpected output: $out"
    echo "ok $name.py"
done

python3 -m unittest -q || fail "unittest"
python3 live.py || fail "live.py"
echo "PASS"
