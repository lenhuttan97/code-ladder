python3 -m pytest -q -p no:cacheprovider misconceptions | grep -E '^(FAILED|E  |[0-9]+ )' | sed -E 's/ in [0-9.]+s//' || true
