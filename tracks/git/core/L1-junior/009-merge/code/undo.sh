source "$(dirname "$0")/lib.sh"
new_repo shop
save "Add menu" menu.txt "trà 30000"
git switch -q -c experiment
save "Try logo" logo.txt "logo"
git switch -q main
save "Add address" address.txt "12 Lê Lợi"
git merge -q --no-edit experiment
run git log --format=%s -1
run git reset --hard -q ORIG_HEAD
run git log --format=%s
run git branch --no-merged
