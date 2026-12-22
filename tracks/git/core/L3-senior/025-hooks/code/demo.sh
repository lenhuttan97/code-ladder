source ./repo.inc
git init -q shop && cd shop
source "$here/install.inc"

echo 'print("hello")' > app.py
git add . && git commit -q -m "feat: say hello" && echo "1. accepted"

echo 'KEY = "AKIAIOSFODNN7EXAMPLE"' > settings.py
git add settings.py
git commit -m "feat: add settings" || echo "2. refused"
git reset -q && rm settings.py

echo 'print("hello' > app.py
git commit -am "fix: message" || echo "3. refused"
git restore app.py

git commit --allow-empty -m "stuff" || echo "4. refused"
git log --oneline --format='%s'
