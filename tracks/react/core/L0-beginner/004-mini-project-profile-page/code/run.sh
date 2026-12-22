#!/usr/bin/env bash
# Check a profile page. Usage: bash run.sh [folder with index.html]
# Without a folder it checks the sample site, and that the unfinished one is rejected.
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
if [[ $# -gt 0 ]]; then
    python3 "$here/check.py" "$1" "$here/checks.js"
    echo "PASS"
    exit
fi
cd "$here"
python3 check.py site checks.js || { echo "FAIL" >&2; exit 1; }
out="$(python3 check.py site_unfinished checks.js || true)"
[[ "$(grep -c '^FAIL' <<<"$out")" == 7 ]] || { echo "FAIL: site_unfinished: $out" >&2; exit 1; }
echo "PASS"
