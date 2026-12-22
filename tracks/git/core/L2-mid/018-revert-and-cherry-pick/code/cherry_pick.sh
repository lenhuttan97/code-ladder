source "$(dirname "$0")/lib.sh"
new_repo shop
save "Add menu" menu.txt "trà 30000"
git branch release
save "Start new design" design.txt "nháp"
save "Fix wrong price" menu.txt "trà 32000"
fix="$(git rev-parse --short HEAD)"

run git log --oneline
run git switch -q release
run git cherry-pick -x "$fix"
run git log --format=%s%n%b -1
run ls
