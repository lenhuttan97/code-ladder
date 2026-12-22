python3 -m pytest -q -p no:cacheprovider failing | sed -E 's/ in [0-9.]+s//' || true
