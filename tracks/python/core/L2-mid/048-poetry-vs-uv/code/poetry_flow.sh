export POETRY_VIRTUALENVS_IN_PROJECT=true POETRY_NO_INTERACTION=1
dir=$(mktemp -d); cd "$dir"
echo '$ poetry new shop && cd shop'
poetry new -q shop && cd shop && ls
echo '$ poetry add "httpx>=0.28,<1"'
poetry add -q "httpx>=0.28,<1"
echo '$ poetry add --group dev pytest'
poetry add -q --group dev pytest
grep -A2 '^dependencies' pyproject.toml
sed -n '/dependency-groups\|tool.poetry.group/,/^$/p' pyproject.toml | sed -E 's/pytest \(.*\)/pytest (...)/' | head -5
echo '$ poetry run python -c "import httpx; print(httpx.__name__)"'
poetry run python -c "import httpx; print(httpx.__name__)"
echo '$ poetry check --lock'
poetry check --lock
