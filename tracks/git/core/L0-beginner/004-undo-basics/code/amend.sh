source "$(dirname "$0")/lib.sh"
source "$here/shop.sh"
put gio-mo-cua.txt "8h-22h"
run git add gio-mo-cua.txt
run git commit -q -m "Add openning hours"
run git log --oneline -n 2
run git commit -q --amend -m "Add opening hours"
run git log --oneline -n 2
