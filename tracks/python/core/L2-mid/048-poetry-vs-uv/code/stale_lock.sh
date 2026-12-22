export UV_NO_PROGRESS=1
dir=$(mktemp -d); cd "$dir"
uv init -q --vcs none shop && cd shop && uv add -q "idna<3.10"
sed -i 's/idna<3.10/idna<3.9/' pyproject.toml
echo '$ uv sync --locked'
uv sync --locked 2>&1 | grep -v '^$' | tail -2
echo '$ uv lock && uv sync --locked'
uv lock -q && uv sync -q --locked && echo ok
