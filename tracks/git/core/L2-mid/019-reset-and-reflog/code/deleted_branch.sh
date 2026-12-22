source "$(dirname "$0")/lib.sh"
new_repo shop
save "Add menu" menu.txt "trà"
git switch -q -c feature
save "Add cart" cart.txt "giỏ"
git switch -q main

run git branch -D feature
run git reflog -3
run git branch feature HEAD@{1}
run git log --oneline feature
