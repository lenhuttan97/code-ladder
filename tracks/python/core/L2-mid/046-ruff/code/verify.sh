export RUFF_NO_CACHE=true
echo '$ ruff check clean.py && ruff format --check clean.py'
ruff check clean.py && ruff format --check clean.py
