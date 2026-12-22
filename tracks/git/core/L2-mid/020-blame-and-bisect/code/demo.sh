source "$(dirname "$0")/lib.sh"
source "$here/shop.sh"
build_history

run bash total.sh 100 3
run git log --oneline
run git bisect start HEAD HEAD~8
run git bisect run bash test.sh
run git bisect reset
