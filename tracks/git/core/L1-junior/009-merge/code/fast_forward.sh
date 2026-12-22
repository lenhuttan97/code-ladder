source "$(dirname "$0")/lib.sh"
new_repo shop
save "Add menu" menu.txt "trà 30000"
git switch -q -c add-hours
save "Add hours" hours.txt "8h-22h"
git switch -q main
run git log --all --graph --format='%s (%D)'
run git merge add-hours --stat
run git log --graph --format='%s (%D)'
