#!/usr/bin/env bash
# check.sh <group/track> <nnn>...: run each code/run.sh. A line "# image: <name>" in run.sh runs it inside that image.
ROOT=$(cd "$(dirname "$0")/../.." && pwd); track=$1; shift
one() {
  d=$(ls -d "$ROOT"/tracks/$track/L*/"$1"-* 2>/dev/null) || { echo "MISSING $1"; return; }
  [ -f "$d/code/run.sh" ] || { echo "NOCODE $1"; return; }
  image=$(sed -n 's/^# image: *//p' "$d/code/run.sh"); [ -z "$image" ] && [ -n "$IMAGE" ] && image=$IMAGE
  if [ -n "$image" ]; then
    out=$(timeout 900 docker run --rm --init -u "$(id -u):$(id -g)" -e HOME=/tmp -v "$d/code:/src:ro" "$image" bash -c 'cp -r /src /tmp/w && cd /tmp/w && bash run.sh' 2>&1 | tail -25)
  else out=$(cd "$d/code" && PYTHONDONTWRITEBYTECODE=1 timeout 900 bash run.sh 2>&1 | tail -25); fi
  case "$out" in *PASS) echo "PASS $1";; *) echo "BAD $1: $out";; esac
}
for n in "$@"; do one "$n"; done
