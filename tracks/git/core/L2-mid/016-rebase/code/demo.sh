source "$(dirname "$0")/lib.sh"
new_repo shop
save "Add menu" menu.txt "trà"
git switch -q -c feature
save "Add cart" cart.txt "giỏ"
save "Add checkout" checkout.txt "thanh toán"
git switch -q main
save "Fix typo" readme.txt "tiệm trà"
git switch -q feature

run git log --oneline --graph --all
run git rebase -q main
run git log --oneline --graph --all

run git switch -q main
run git merge --ff-only feature
run git log --oneline -1
