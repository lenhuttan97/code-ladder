#!/usr/bin/env bash
# Run the Python solutions; they check themselves with assert.
set -euo pipefail
cd "$(dirname "$0")"

python3 arrays_and_hashing.py

echo "PASS"
