#!/usr/bin/env bash
# image: ladder-springboot
# Each folder is one example (package = folder name, entry point <folder>/Main.java), compared with expected/<folder>.txt.
# <folder>/resources/ is put on the classpath root (application.yaml). Logging is off unless a Run with line turns it on.
# A broken* folder must exit with an error. A first line "// Run with: java <flags>" in Main.java adds JVM flags.
# RECORD=1 bash run.sh rewrites expected/.
set -euo pipefail
cd "$(dirname "$0")"
export LC_ALL=C.UTF-8

fail() { echo "FAIL: $*" >&2; exit 1; }

out="$(mktemp -d)"
trap 'rm -rf "$out"' EXIT
lib=/opt/boot/lib
if [[ ! -d $lib ]]; then
    mvn -q dependency:copy-dependencies -DoutputDirectory="$out/lib" || fail "mvn"
    lib="$out/lib"
fi
mkdir -p expected

for dir in */; do
    name="${dir%/}"
    [[ $name == expected || $name == target ]] && continue
    mkdir -p "$out/$name"
    mapfile -t sources < <(find "$name" -name '*.java')
    javac -Xlint:all,-serial,-processing,-try -parameters -cp "$lib/*" -d "$out/$name" "${sources[@]}" || fail "javac $name"
    if [[ -d $name/resources ]]; then cp -r "$name/resources/." "$out/$name/"; fi
    read -r -a flags <<< "$(sed -n '1s#^// Run with: java ##p' "$name/Main.java")"
    status=0
    actual="$(java -Dspring.main.banner-mode=off -Dlogging.level.root=OFF "${flags[@]}" -cp "$out/$name:$lib/*" "$name.Main" 2> "$out/$name.err")" || status=$?
    if [[ $name == broken* ]]; then
        [[ $status -ne 0 ]] || fail "$name must fail"
    else
        [[ $status -eq 0 ]] || fail "$name: $(tail -5 "$out/$name.err")"
    fi
    if [[ ${RECORD:-} ]]; then echo "$actual" > "expected/$name.txt"; echo "--- $name"; echo "$actual"; fi
    [[ "$actual" == "$(cat "expected/$name.txt")" ]] || fail "$name: unexpected output: $actual"
    echo "ok $name"
done

echo "PASS"
