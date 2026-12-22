# Sourced after lib.sh: a bare "server" and two clones, lan/ and minh/.
git init -q --bare -b main server.git
git clone -q server.git lan 2>/dev/null
cd lan
git switch -q -c main 2>/dev/null || true
save "Add menu" menu.txt "trà 30000"
git push -q -u origin main
cd ..
git clone -q server.git minh

# as <person>: step into that person's clone and commit under that name
as() {
    cd "$work/$1"
    export GIT_AUTHOR_NAME="$1" GIT_COMMITTER_NAME="$1"
    echo "# $1"
}
