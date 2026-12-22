source "$(dirname "$0")/lib.sh"
new_repo shop
save "Add menu" menu.txt "trà"
git switch -q -c feature
save "Add broken cart" cart.txt "hỏng"
git switch -q main
save "Add hours" hours.txt "8h"
tick
git merge -q --no-ff -m "Merge feature" feature

run git revert --no-edit HEAD
run git revert --no-edit -m 1 HEAD
run ls
echo "--- fix on the branch, then merge again"
git switch -q feature
save "Repair cart" repair.txt "đã sửa"
git switch -q main
run git merge -q -m "Merge feature again" feature
run ls
