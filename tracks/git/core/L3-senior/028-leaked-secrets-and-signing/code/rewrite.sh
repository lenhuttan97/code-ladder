REAL_UV_CACHE="$(uv cache dir)"
source ./repo.inc
export REAL_UV_CACHE
git init -q --bare server.git
git clone -q server.git shop 2> /dev/null && cd shop
commit app.txt "v1" "Start"
commit .env "API_KEY=s3cret-123" "Add settings"
commit app.txt "v2" "Second version"
git push -q origin main
git clone -q ../server.git ../colleague

found() { git -C "$1" log --all --oneline -S's3cret-123' | wc -l; }
echo "commits with the secret, before: $(found .)"
UV_CACHE_DIR="$REAL_UV_CACHE" uv tool run -q git-filter-repo==2.47.0 --force --invert-paths --path .env > /dev/null 2>&1
echo "after, in this clone:            $(found .)"
git log --format='%s'

git push -q --force ../server.git main
echo "on the server:                   $(found ../server.git)"
echo "in a colleague's clone:          $(found ../colleague)"
