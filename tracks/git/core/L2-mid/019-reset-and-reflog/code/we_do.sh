source "$(dirname "$0")/lib.sh"
new_repo shop
save "Add menu" menu.txt "trà"
save "Add cart" cart.txt "giỏ"

run git branch feature
run git reset -q --hard HEAD~1
run git log --oneline --all --graph
run git switch -q feature
run ls
