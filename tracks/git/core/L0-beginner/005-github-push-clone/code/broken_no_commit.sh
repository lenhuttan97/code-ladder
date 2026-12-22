source "$(dirname "$0")/lib.sh"
git init -q --bare -b main github.git
new_repo quan-nuoc
git remote add origin ../github.git
run git push -u origin main
