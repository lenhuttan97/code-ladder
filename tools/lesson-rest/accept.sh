#!/usr/bin/env bash
# accept.sh "<commit message>" <group/track> <nnn>...  (lead only): recheck, mark verified, commit these lessons
set -euo pipefail
cd "$(dirname "$0")/../.."; T=tools/lesson-rest; msg=$1 track=$2; shift 2
out=$("$T/check.sh" "$track" "$@"); echo "$out"
if grep -vqE '^(PASS|NOCODE)' <<<"$out"; then echo "not accepted"; exit 1; fi
"$T/lint.sh" "$track" "$@"
for n in "$@"; do d=$(ls -d tracks/$track/L*/"$n"-*); sed -i '0,/^status: draft/s//status: verified/' "$d/lesson.md"; git add "$d"; done
git add -u docs/plans/2026-12-23-remaining-lessons-plan.md
git diff --cached --name-only | grep -E '__pycache__|\.env$|node_modules|\.sqlite|\.db$|\.pt$' && { echo "unexpected files"; exit 1; }
git commit -qm "$msg" -m "Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>"
git show --stat --format='%h %s' HEAD | sed -n '1p;$p'
