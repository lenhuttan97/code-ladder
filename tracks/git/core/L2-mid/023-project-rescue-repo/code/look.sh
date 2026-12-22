source "$(dirname "$0")/lib.sh"
source "$here/broken_repo.sh"
build_broken_repo

run git log --oneline --decorate
run git branch
run git status --short
run git stash list
run bash total.sh 100 3
