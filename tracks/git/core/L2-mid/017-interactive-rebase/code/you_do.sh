source "$(dirname "$0")/lib.sh"
new_repo shop
save "Add menu" menu.txt "trà"
save "Add debug print" debug.txt "print"
save "Add cart" cart.txt "giỏ"

GIT_SEQUENCE_EDITOR="sed -i '1s/^pick/drop/'" run git rebase -q -i HEAD~2
run git log --oneline
run ls
