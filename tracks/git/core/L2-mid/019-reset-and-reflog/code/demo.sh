source "$(dirname "$0")/lib.sh"
prepare() {
    cd "$work"
    new_repo "$1"
    save "Add menu" menu.txt "trà"
    save "Add cart" cart.txt "giỏ"
}

prepare soft
run git reset -q --soft HEAD~1
run git status --short
prepare mixed
run git reset -q --mixed HEAD~1
run git status --short
prepare hard
run git reset -q --hard HEAD~1
run git status --short
run ls
