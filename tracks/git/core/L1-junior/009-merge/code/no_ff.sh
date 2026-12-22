source "$(dirname "$0")/lib.sh"
new_repo shop
save "Add menu" menu.txt "trà 30000"
git switch -q -c add-hours
save "Add hours" hours.txt "8h-22h"
save "Fix hours" hours.txt "8h-21h"
git switch -q main
run git merge --no-ff -q --no-edit add-hours
run git log --graph --format=%s
run git log --first-parent --format=%s
