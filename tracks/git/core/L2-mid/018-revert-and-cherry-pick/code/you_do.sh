source "$(dirname "$0")/lib.sh"
new_repo shop
save "Add menu" menu.txt "trà"
git switch -q -c wrong-branch
save "Add cart" cart.txt "giỏ"
save "Add coupon" coupon.txt "giảm"

run git switch -q main
run git cherry-pick wrong-branch~2..wrong-branch
run git log --format=%s
