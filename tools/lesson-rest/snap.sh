#!/usr/bin/env bash
# snap.sh <code dir> <file>...: record real output in expected/<name>.txt, in the image named in run.sh ("# image: ...") or on the host.
# broken_* must fail; its stderr is recorded too.
code=$(cd "$1" && pwd); shift; mkdir -p "$code/expected"
image=$(sed -n 's/^# image: *//p' "$code/run.sh" 2>/dev/null)
body='cd "$W"; export PYTHONDONTWRITEBYTECODE=1 NO_COLOR=1 COLUMNS=100
for f in "$@"; do case $f in *.py) r=python3;; *.js|*.mjs|*.cjs) r=node;; *.java) r=java;; *) r=bash;; esac
o="$E/${f%.*}.txt"; mkdir -p "$(dirname "$o")"
case $f in broken_*) $r "$f" > "$o" 2>&1 && echo "DID NOT FAIL $f";; *) $r "$f" > "$o" || echo "EXIT $? $f";; esac
sed -i "s#$PWD/##g" "$o"; echo "--- $f"; cat "$o"; done'
if [ -n "$image" ]; then docker run --rm --init -u "$(id -u):$(id -g)" -e HOME=/tmp -e W=/tmp/w -e E=/src/expected -v "$code:/src" "$image" bash -c 'cp -r /src /tmp/w; '"$body" _ "$@"
else W=$code E=$code/expected bash -c "$body" _ "$@"; fi
