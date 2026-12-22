dir=$(mktemp -d); cp messy.py pyproject.toml "$dir"; cd "$dir"
export RUFF_NO_CACHE=true
echo '$ ruff check --output-format=concise'
ruff check --output-format=concise || true
echo
echo '$ ruff check --fix --output-format=concise'
ruff check --fix --output-format=concise || true
echo
echo '$ ruff format'
ruff format
echo '$ cat messy.py'
cat messy.py
