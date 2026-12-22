python3 -m pytest -q -p no:cacheprovider misconceptions 2>&1 | grep -E 'passed|failed|PytestReturn' | sed -E 's/ in [0-9.]+s//' || true
