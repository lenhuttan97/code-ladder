source ./repo.inc
git init -q --bare server.git
git clone -q server.git shop 2> /dev/null && cd shop
mkdir .githooks && cp "$here/pre-push" .githooks/ && git config core.hooksPath .githooks
commit app.txt "v1" "Start"
git push -q origin main 2>&1 | head -1 || true
git switch -q -c add-search
git push -q origin add-search && echo "branch pushed"
