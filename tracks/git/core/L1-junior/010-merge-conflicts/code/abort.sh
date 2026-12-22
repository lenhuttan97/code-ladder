source "$(dirname "$0")/lib.sh"
new_repo shop
save "Add menu" menu.txt "trà 30000"
git switch -q -c raise-price
save "Raise tea price" menu.txt "trà 35000"
git switch -q main
save "Lower tea price" menu.txt "trà 25000"
run git merge -q raise-price
run git merge --abort
run git status --short
run cat menu.txt
