node --max-old-space-size=40 samples/keep_all.mjs 2>&1 | grep -o 'FATAL ERROR.*'
exit 1
