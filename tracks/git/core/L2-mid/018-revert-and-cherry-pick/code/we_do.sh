source "$(dirname "$0")/lib.sh"
new_repo shop
save "Add menu" menu.txt "trà"
save "Raise price" price.txt "35000"

run git revert --no-edit HEAD
run git revert --no-edit HEAD
run cat price.txt
run git log --format=%s
