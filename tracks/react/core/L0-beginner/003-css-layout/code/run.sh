#!/usr/bin/env bash
# Check every page of this lesson in a headless Chromium or Chrome.
set -euo pipefail
cd "$(dirname "$0")"
python3 check.py || { echo "FAIL" >&2; exit 1; }
echo "PASS"
