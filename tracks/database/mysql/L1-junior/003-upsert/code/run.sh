#!/usr/bin/env bash
# Run every .sql file in its own database on a throwaway MySQL container and
# compare the mysql output with expected/<name>.txt. setup.sql runs first, silently.
set -euo pipefail
cd "$(dirname "$0")"

fail() { echo "FAIL: $*" >&2; exit 1; }

container="$(docker run -d --rm -e MYSQL_ROOT_PASSWORD=learn mysql:8.4)"
trap 'docker stop -t 1 "$container" >/dev/null' EXIT
mysql() { docker exec -i -e MYSQL_PWD=learn "$container" mysql -h 127.0.0.1 -uroot --default-character-set=utf8mb4 --table --force "$@"; }
for _ in $(seq 90); do mysql -e 'SELECT 1' >/dev/null 2>&1 && break; sleep 1; done

for file in *.sql; do
  name="${file%.sql}"
  [[ "$name" == setup ]] && continue
  mysql -e "CREATE DATABASE \`$name\`"
  [[ -f setup.sql ]] && mysql "$name" <setup.sql >/dev/null
  out="$(mysql "$name" <"$file" 2>&1 | sed 's/[[:space:]]*$//; s/#sql-[0-9a-f_]*/#sql-temp/')"
  if [[ -n "${RECORD:-}" ]]; then mkdir -p expected; printf '%s\n' "$out" >"expected/$name.txt"; continue; fi
  [[ "$out" == "$(cat "expected/$name.txt")" ]] || fail "$file: $out"
  grep -q '^ERROR ' <<<"$out" && [[ "$name" != broken_* ]] && fail "$file must not fail"
  echo "ok $file"
done

echo "PASS"
