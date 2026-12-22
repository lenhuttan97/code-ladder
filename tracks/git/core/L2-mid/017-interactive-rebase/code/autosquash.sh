source "$(dirname "$0")/lib.sh"
new_repo shop
save "Add menu" menu.txt "trà"
git switch -q -c feature
save "Add cart" cart.txt "giỏ"
save "Add coupon" coupon.txt "giảm 10%"

target="$(git rev-parse --short HEAD~1)"
echo "giỏ hàng" > cart.txt
run git add cart.txt
run git commit -q --fixup "$target"
run git log --oneline main..feature
run git rebase -q --autosquash main
run git log --oneline main..feature
