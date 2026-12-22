export UV_NO_PROGRESS=1
dir=$(mktemp -d); cd "$dir"
echo '$ uv init shop && cd shop'
uv init -q --vcs none shop && cd shop && ls
echo '$ uv add "httpx>=0.28,<1"'
uv add -q "httpx>=0.28,<1"
echo '$ uv add --dev pytest'
uv add -q --dev pytest
sed -n '/^dependencies/,$p' pyproject.toml | sed -E 's/pytest>=[0-9.]+/pytest>=.../'
echo '$ uv run python -c "import httpx; print(httpx.__name__)"'
uv run -q python -c "import httpx; print(httpx.__name__)"
echo '$ uv sync --locked'
uv sync -q --locked && echo ok
