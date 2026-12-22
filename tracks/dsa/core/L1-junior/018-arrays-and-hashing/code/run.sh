#!/usr/bin/env bash
# Run the Python solutions; they check themselves with assert.
set -euo pipefail
cd "$(dirname "$0")"

python3 arrays_and_hashing.py
python3 we_do_first_unique.py
python3 you_do.py

echo "PASS"
