source "$(dirname "$0")/lib.sh"
new_repo shop
save "Add menu" menu.txt "trà 30000"
save "Free drinks for everyone" menu.txt "trà 0"
save "Add opening hours" hours.txt "8h-22h"

run git log --oneline
run git revert --no-edit HEAD~1
run git log --oneline
run cat menu.txt
run ls
