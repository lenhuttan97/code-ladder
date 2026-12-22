source "$(dirname "$0")/lib.sh"
new_repo shop
save "Add menu" menu.txt "trà"
save "Add cart" cart.txt "giỏ"
save "Add coupon" coupon.txt "giảm 10%"

run git reset -q --hard HEAD~2
run git log --oneline
run git reflog
run git reset -q --hard HEAD@{1}
run git log --oneline
