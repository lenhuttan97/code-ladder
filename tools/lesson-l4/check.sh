#!/usr/bin/env bash
# check.sh <group/track> [nnn...]: run every run.sh in parallel
cd "$(dirname "$0")/../../tracks/$1/L4-master" || exit 1; shift
export PYTHONDONTWRITEBYTECODE=1
if [ $# -eq 0 ]; then set -- $(ls | cut -c1-3); fi
for n in "$@"; do for r in $n-*/code/run.sh; do [ -f "$r" ] && echo "$r"; done; done | xargs -P 6 -I{} sh -c 'o=$(bash {} 2>&1 | tail -4); case "$o" in *PASS) echo "PASS {}";; *) echo "BAD {}: $o";; esac' | sort
