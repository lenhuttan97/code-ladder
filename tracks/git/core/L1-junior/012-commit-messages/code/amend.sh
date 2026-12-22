source "$(dirname "$0")/lib.sh"
new_repo shop
save "chore: add menu" menu.txt "trà 30000"
save "fxi price" menu.txt "trà 35000"
run git commit -q --amend -m "fix: correct tea price"
run git log --format=%s
