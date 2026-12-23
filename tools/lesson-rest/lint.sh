#!/usr/bin/env bash
# lint.sh <group/track> <nnn>...: mechanical acceptance checks on lesson.md and quiz.md
ROOT=$(cd "$(dirname "$0")/../.." && pwd); track=$1; shift
for n in "$@"; do d=$(ls -d "$ROOT"/tracks/$track/L*/"$n"-*) || continue
  grep -rnP '[\x{0E00}-\x{0E7F}\x{AC00}-\x{D7AF}\x{3040}-\x{30FF}\x{4E00}-\x{9FFF}\x{0400}-\x{04FF}]' "$d" --include=*.md | sed 's/^/STRAY /' | cut -c1-200
  grep -niE 'ví von|TODO|@@|UNVERIFIED' "$d"/*.md | sed "s/^/WORD $n /"
  grep -rnE 'sk-ant-[A-Za-z0-9]{8}|sk-[A-Za-z0-9]{20}' "$d" | sed 's/^/SECRET /'
  find "$d" -name node_modules -prune -o \( -name __pycache__ -o -name '*.class' -o -name '.venv' -o -name target -o -size +1M \) -print | sed 's/^/LEFTOVER /'
  python3 -c 'import sys,yaml; yaml.safe_load(open(sys.argv[1],encoding="utf-8").read().split("\n---\n",1)[0])' "$d/lesson.md" 2>&1 | tail -1 | sed "s/^/BADYAML $n /"
  echo "lint $n: $(wc -l < "$d/lesson.md") lines, $(grep -cE '^[0-9]+\.' "$d/quiz.md") numbered quiz lines, $(sed -n 's/^status: *//p' "$d/lesson.md")"
done
