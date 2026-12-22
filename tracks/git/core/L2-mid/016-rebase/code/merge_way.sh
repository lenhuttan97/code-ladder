source "$(dirname "$0")/lib.sh"
new_repo shop
save "Add menu" menu.txt "trà"
git switch -q -c feature
save "Add cart" cart.txt "giỏ"
save "Add checkout" checkout.txt "thanh toán"
git switch -q main
save "Fix typo" readme.txt "tiệm trà"
git switch -q feature

run git merge -q -m "Merge main into feature" main
run git log --oneline --graph
