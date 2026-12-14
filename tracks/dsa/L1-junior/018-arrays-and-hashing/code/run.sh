#!/usr/bin/env bash
# Run the Java and Python solutions; each checks itself on the same cases.
set -euo pipefail
cd "$(dirname "$0")"

echo "== Java =="
java ArraysAndHashing.java

echo "== Python =="
python3 arrays_and_hashing.py

echo "PASS"
