#!/usr/bin/env bash
# Compile addon.c with gcc. The headers come from the Node.js download for the running version.
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p build
headers="$(node -p 'path.resolve(process.execPath, "..", "..", "include", "node")')"
if [[ ! -f "$headers/node_api.h" ]]; then
    url="$(node -p process.release.headersUrl)"
    [[ -f build/headers.tar.gz ]] || curl -fsSL "$url" -o build/headers.tar.gz
    tar -xzf build/headers.tar.gz -C build --strip-components=1
    headers="$PWD/build/include/node"
fi
gcc -O2 -Wall -Wno-unused-parameter -shared -fPIC -I"$headers" addon.c -o build/addon.node
