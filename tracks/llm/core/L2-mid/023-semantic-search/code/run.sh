#!/usr/bin/env bash
# Starts a throwaway PostgreSQL with pgvector, runs every example in a Python container that shares
# its network, compares the output with expected/<name>.txt and runs pytest. RECORD=1 rewrites expected/.
set -euo pipefail
cd "$(dirname "$0")"

fail() { echo "FAIL: $*" >&2; exit 1; }

db="$(docker run -d --rm -e POSTGRES_PASSWORD=learn pgvector/pgvector:1.0.0-pg18)"
trap 'docker stop -t 1 "$db" >/dev/null' EXIT
for _ in $(seq 60); do
    docker exec "$db" psql -U postgres -h 127.0.0.1 -c 'SELECT 1' >/dev/null 2>&1 && break
    sleep 0.5
done

py() {
    docker run --rm --init --network "container:$db" -u "$(id -u):$(id -g)" -e HOME=/tmp \
        -e PGHOST=127.0.0.1 -e PGUSER=postgres -e PGPASSWORD=learn -e PYTHONDONTWRITEBYTECODE=1 \
        -v "$PWD:/w:ro" -w /w ladder-llmapi python "$@"
}

mkdir -p expected
for file in demo.py compare.py code_query.py plan.py misconception_order.py broken_dimensions.py; do
    name="${file%.py}"
    if [[ "$name" == broken_* ]]; then
        out="$(py "$file" 2>&1)" && fail "$file must fail"
        out="${out//\/w\//}"
    else
        out="$(py "$file")" || fail "$file exited with an error"
    fi
    if [[ -n "${RECORD:-}" ]]; then printf '%s\n' "$out" >"expected/$name.txt"; continue; fi
    [[ "$out" == "$(cat "expected/$name.txt")" ]] || fail "$file: unexpected output: $out"
    echo "ok $file"
done

py -m pytest -q -p no:cacheprovider test_search.py || fail "pytest"

echo "PASS"
