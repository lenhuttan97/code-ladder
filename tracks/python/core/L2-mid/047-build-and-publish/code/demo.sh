dir=$(mktemp -d); cp -r project/. "$dir"; cd "$dir"
echo '$ python -m build'
python3 -m build 2>&1 | tail -1
echo '$ python -m zipfile -l dist/*.whl'
python3 -m zipfile -l dist/*.whl | awk 'NR > 1 {print $1}'
echo '$ twine check dist/*'
twine check dist/* | sed 's/\x1b\[[0-9;]*m//g'
echo '$ (new environment) pip install dist/*.whl && wordcount poem.txt -n 1'
python3 -m venv /tmp/fresh-$$
/tmp/fresh-$$/bin/pip install -q --disable-pip-version-check dist/*.whl
cd /tmp && echo 'mưa rơi mưa' > poem.txt && /tmp/fresh-$$/bin/wordcount poem.txt -n 1
rm -rf /tmp/fresh-$$
