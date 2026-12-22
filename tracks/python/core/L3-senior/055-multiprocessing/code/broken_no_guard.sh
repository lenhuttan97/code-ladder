timeout 5 python3 samples/no_guard.py 2>&1 | grep -m1 -A1 "An attempt has been made" | sed 's/^ *//'
exit 1
