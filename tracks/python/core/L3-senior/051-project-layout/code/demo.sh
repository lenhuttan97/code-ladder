# Install the project into a throwaway environment, then use it like a customer would.
set -e
env="$(mktemp -d)"
trap 'rm -rf "$env"' EXIT
uv venv -q "$env"
VIRTUAL_ENV="$env" uv pip install -q --editable shop
"$env/bin/shop-report" shop/sales.csv
"$env/bin/python" -m unittest discover -s shop/tests 2>&1 | tail -1
