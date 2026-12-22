# A server with one protected branch, and a clone to work in.
git init -q --bare server.git
git clone -q server.git shop 2> /dev/null
cd shop
commit app.py 'print("v1")' "feat: start"
git push -q origin main
cp "$here/pre-receive" ../server.git/hooks/
push() { git push "$@" 2>&1 | grep -E '^remote: |new branch|->' | sed 's/ *$//' | head -1 || true; }
