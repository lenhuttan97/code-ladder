source "$(dirname "$0")/lib.sh"
new_repo shop
save "Add menu" menu.txt "trà"
git switch -q -c feature
save "Add cart" cart.txt "giỏ"
save "Add coupon" coupon.txt "giảm"
git switch -q main
save "Add hours" hours.txt "8h"
git switch -q feature

run git rebase -q main
run git reset -q --hard ORIG_HEAD
run git log --oneline --graph --all
