source "$(dirname "$0")/lib.sh"
new_repo shop
save "Add menu" menu.txt "trà 30000"
git switch -q -c done-work
save "Add opening hours" hours.txt "8h-22h"
git switch -q main
git merge -q done-work
git switch -q -c experiment
save "Try new logo" logo.txt "logo"
git switch -q main
run git branch -d done-work
run git branch -d experiment
run git branch
