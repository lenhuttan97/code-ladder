python3 -m pytest -q -s -p no:cacheprovider lifecycle | tr '\n' ' ' | sed -E 's/\]\.? ?\[/]\n[/g; s/ in [0-9.]+s//'
echo
