source ./repo.inc
git init -q shop && cd shop
source "$here/install.inc"
echo 'x = (' > app.py
git add app.py
echo 'x = 1' > app.py
echo "working folder is fine, the staged version is not:"
git commit -m "feat: add x" || true
