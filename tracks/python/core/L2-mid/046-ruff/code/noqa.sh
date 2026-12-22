dir=$(mktemp -d); cd "$dir"
printf 'import json  # noqa: F401\nimport os  # noqa\nprint("hi")  # noqa: F841\n' > a.py
ruff check --no-cache --select F,RUF100 --output-format=concise a.py || true
