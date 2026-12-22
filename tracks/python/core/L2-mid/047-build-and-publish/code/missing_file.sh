dir=$(mktemp -d); cp -r project/. "$dir"; cd "$dir"
sed -i 's#^packages = .*#only-include = ["src/wordcount/__init__.py"]\nsources = ["src"]#' pyproject.toml
python3 -m build --wheel > /dev/null 2>&1
python3 -m venv /tmp/fresh-$$
/tmp/fresh-$$/bin/pip install -q --disable-pip-version-check dist/*.whl
cd /tmp && /tmp/fresh-$$/bin/wordcount poem.txt 2>&1 | tail -1
rm -rf /tmp/fresh-$$
