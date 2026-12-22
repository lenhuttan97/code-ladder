#!/usr/bin/env bash
# Run every .sql file in its own database on a throwaway PostgreSQL container and
# compare the psql output with expected/<name>.txt. setup.sql runs first, silently.
set -euo pipefail
cd "$(dirname "$0")"

fail() { echo "FAIL: $*" >&2; exit 1; }

container="$(docker run -d --rm -e POSTGRES_PASSWORD=learn postgres:18)"
trap 'docker stop -t 1 "$container" >/dev/null' EXIT
psql() { docker exec -i "$container" psql -X -q -U postgres -h 127.0.0.1 -P null=NULL "$@"; }
for _ in $(seq 60); do psql -c 'SELECT 1' >/dev/null 2>&1 && break; sleep 0.5; done

for file in *.sql; do
  name="${file%.sql}"
  [[ "$name" == setup ]] && continue
  psql -c "CREATE DATABASE $name"
  [[ -f setup.sql ]] && psql -d "$name" -v ON_ERROR_STOP=1 <setup.sql >/dev/null
  out="$(psql -d "$name" <"$file" 2>&1 | sed 's/[[:space:]]*$//')"
  if [[ -n "${RECORD:-}" ]]; then mkdir -p expected; printf '%s\n' "$out" >"expected/$name.txt"; continue; fi
  [[ "$out" == "$(cat "expected/$name.txt")" ]] || fail "$file: $out"
  grep -q '^ERROR:' <<<"$out" && [[ "$name" != broken_* ]] && fail "$file must not fail"
  echo "ok $file"
done

echo "PASS"
