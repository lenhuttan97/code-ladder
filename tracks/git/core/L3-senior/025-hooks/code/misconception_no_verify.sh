source ./repo.inc
git init -q shop && cd shop
source "$here/install.inc"
git add . && git commit -q -m "chore: add hooks"

echo 'KEY = "AKIAIOSFODNN7EXAMPLE"' > settings.py
git add settings.py
git commit -q --no-verify -m "anything" && echo "the secret is committed"

cd .. && git clone -q shop colleague && cd colleague
echo "hooksPath after clone: '$(git config core.hooksPath || true)'"
