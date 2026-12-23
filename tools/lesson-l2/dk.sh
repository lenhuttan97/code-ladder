#!/usr/bin/env bash
# dk.sh snap|check <image> <group/track> [nnn...]: run examples in throwaway containers, in parallel
mode=$1 image=$2 track=$3; shift 3
W=$(cd "$(dirname "$0")/../.." && pwd); cd $W/tracks/$track/L2-mid || exit 1
one(){ d=$(ls -d $1-*)/code
if [ $mode = check ]; then o=$(timeout 200 docker run --rm --init -u $(id -u):$(id -g) $DOCKER_ARGS -v $PWD/$d:/src:ro $image bash -c 'cp -r /src /tmp/w && cd /tmp/w && bash run.sh' 2>&1 | tail -25); case "$o" in *PASS) echo "PASS $d";; *) echo "BAD $d: $o";; esac
else timeout 200 docker run --rm --init -u $(id -u):$(id -g) $DOCKER_ARGS -v $PWD/$d:/src $image bash -c 'cp -r /src /tmp/w; cd /tmp/w; export PYTHONDONTWRITEBYTECODE=1 NO_COLOR=1 COLUMNS=100; mkdir -p /src/expected; for f in $(grep -LE "^# module|^\"\"\"module" *.py *.sh 2>/dev/null | grep -vE "^(run|lib)\.sh|^test_|^conftest|^you_do|^manage"); do n=${f%.*}; case $f in *.sh) t=bash;; *) t=python3;; esac; $t $f > /src/expected/$n.txt 2> /tmp/err; s=$?; sed -i "s#/tmp/w/##g" /src/expected/$n.txt; echo "--- $f"; [ $s -ne 0 ] && { echo "EXIT $s"; tail -8 /tmp/err; }; cat /src/expected/$n.txt; done; if [ -f manage.py ]; then python3 manage.py makemigrations --check --dry-run; python3 manage.py test 2>&1 | tail -30; fi; if compgen -G "test_*.py" > /dev/null || compgen -G "tests/test_*.py" > /dev/null; then python3 -m pytest -q -p no:cacheprovider 2>&1 | tail -${PYLINES:-12}; fi' 2>&1 | sed "s|^--- |--- $1 |"; fi; }
[ $# -eq 0 ] && set -- $(ls | cut -c1-3)
for n in "$@"; do one $n > /tmp/dk.$$.$n & done; wait; for n in "$@"; do cat /tmp/dk.$$.$n; rm -f /tmp/dk.$$.$n; done
