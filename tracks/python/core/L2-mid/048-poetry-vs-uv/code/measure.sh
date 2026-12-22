# module: compare cold and warm installs; numbers depend on network and machine
export UV_NO_PROGRESS=1 POETRY_VIRTUALENVS_IN_PROJECT=true POETRY_NO_INTERACTION=1
packages="fastapi sqlalchemy httpx pytest ruff"
now() { date +%s%N; }
dir=$(mktemp -d); cd "$dir"
uv init -q --vcs none a; poetry new -q b
(cd a && uv add -q $packages); (cd b && poetry add -q $packages)
for round in 1 2 3; do
    rm -rf a/.venv b/.venv
    s=$(now); (cd a && uv sync -q --locked); m=$(now); (cd b && poetry install -q); e=$(now)
    echo "round $round: uv $(( (m - s) / 1000000 )) ms, poetry $(( (e - m) / 1000000 )) ms"
done
