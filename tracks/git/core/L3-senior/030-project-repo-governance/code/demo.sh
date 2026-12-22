source ./repo.inc
mkdir shop && cd shop && git init -q
echo "empty repository:"
python3 "$here/audit.py" . || true

cp -r "$here/template/." .
git config core.hooksPath .githooks
git add . && git commit -q -m "chore: add repository rules"
echo "after copying the template:"
python3 "$here/audit.py" .
