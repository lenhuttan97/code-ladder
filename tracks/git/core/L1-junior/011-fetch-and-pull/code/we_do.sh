source "$(dirname "$0")/lib.sh"
source "$here/team.sh"
as minh
save "Lower price" menu.txt "trà 25000"
git push -q
as lan
save "Raise price" menu.txt "trà 35000"
run git fetch -q
run git log --format='%an: %s' main..origin/main
run git diff main origin/main -- menu.txt
