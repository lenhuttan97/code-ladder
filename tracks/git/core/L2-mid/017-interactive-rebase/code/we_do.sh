source "$(dirname "$0")/lib.sh"
new_repo shop
save "Add menu" menu.txt "trà"
save "Add cart" cart.txt "giỏ"
save "oops" cart.txt "giỏ hàng"
save "oops again" cart.txt "giỏ hàng đẹp"

run git reset -q --soft HEAD~3
run git status --short
run git commit -q -m "Add cart"
run git log --oneline
