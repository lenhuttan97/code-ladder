node --trace-gc samples/garbage.mjs | awk '
    /Scavenge/ {young++} /Mark-Compact/ {old++}
    END {print "many young collections:", (young > 20); print "few old ones:", (old < young / 5)}'
