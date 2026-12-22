source "$(dirname "$0")/lib.sh"
new_repo shop
save "Add menu" menu.txt "trà 30000"
save "Raise price" menu.txt "trà 35000"
save "Rename drink" menu.txt "trà sen 35000"

run git revert --no-edit HEAD~1
run git status --short
run cat menu.txt
run git revert --abort
run git status --short
