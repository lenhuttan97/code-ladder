source "$(dirname "$0")/lib.sh"
source "$here/team.sh"
as minh
save "Add hours" hours.txt "8h-22h"
run git push -q
as lan
run git status -sb
run git fetch -q
run git status -sb
run ls
run git log --format=%s main..origin/main
run git pull -q
run ls
