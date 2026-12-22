source "$(dirname "$0")/lib.sh"
source "$here/shop.sh"
run git log
run git log --oneline
run git log --oneline -- menu.txt
run git log --oneline -n 1
