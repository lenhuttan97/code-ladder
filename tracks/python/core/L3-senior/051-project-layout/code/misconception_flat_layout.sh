# money.py sits next to the package, so it is never part of the installed project.
env="$(mktemp -d)"
trap 'rm -rf "$env"' EXIT
uv venv -q "$env"
VIRTUAL_ENV="$env" uv pip install -q ./flat
try='import shop_report; print(shop_report.with_unit(5))'
echo "inside the project folder:"
(cd flat && "$env/bin/python" -c "$try" 2>&1 | tail -1)
echo "on a customer machine:"
(cd / && "$env/bin/python" -c "$try" 2>&1 | tail -1)
