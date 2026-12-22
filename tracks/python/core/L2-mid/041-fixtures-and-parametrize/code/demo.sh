python3 -m pytest -v -p no:cacheprovider test_accounts.py | grep '::' | sed -E 's/ +\[ *[0-9]+%\]//'
