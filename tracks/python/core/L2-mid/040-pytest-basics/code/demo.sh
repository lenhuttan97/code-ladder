clean() { sed -E 's/ in [0-9.]+s//; s/^(platform|rootdir|plugins|cachedir).*//' | grep -v '^$' || true; }
echo '$ pytest -v'
python3 -m pytest -v -p no:cacheprovider test_cart.py | grep '::' | sed -E 's/ +\[ *[0-9]+%\]//'
echo '$ pytest -q'
python3 -m pytest -q -p no:cacheprovider test_cart.py | clean
echo '$ pytest -k discount'
python3 -m pytest -q -p no:cacheprovider -k discount test_cart.py | clean
