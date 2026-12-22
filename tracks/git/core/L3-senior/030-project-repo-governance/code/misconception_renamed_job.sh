source ./repo.inc
cp -r "$here/template" shop && cd shop
sed -i 's/^  test:$/  unit-tests:/' .github/workflows/ci.yml
python3 "$here/audit.py" . || true
