set -e
env="$(mktemp -d)"
trap 'rm -rf "$env"' EXIT
uv venv -q "$env"
VIRTUAL_ENV="$env" uv pip install -q --editable you_do
echo "one two three" | "$env/bin/word-count"
echo "one two" | "$env/bin/python" -m word_count
"$env/bin/python" -m unittest discover -s you_do/tests 2>&1 | tail -1
