echo '$ python3 shapes.py'
python3 shapes.py
echo '$ mypy --strict shapes.py misuse.py'
mypy --strict --cache-dir=/dev/null shapes.py misuse.py | grep -v ': note:' || true
