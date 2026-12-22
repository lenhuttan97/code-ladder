# Type-check the files given as arguments, or the finished examples.
uv run -q --no-project --with mypy==2.5.0 mypy --cache-dir=/dev/null "${@:-finished}"
