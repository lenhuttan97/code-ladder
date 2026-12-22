echo '$ python3 orders.py'
python3 orders.py
echo '$ mypy --strict orders.py'
mypy --strict --cache-dir=/dev/null orders.py
echo '$ mypy --strict broken_types.py'
mypy --strict --cache-dir=/dev/null broken_types.py || true
