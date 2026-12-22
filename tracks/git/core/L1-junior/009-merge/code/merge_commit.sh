source "$(dirname "$0")/lib.sh"
new_repo shop
save "Add menu" menu.txt "trà 30000"
git switch -q -c add-hours
save "Add hours" hours.txt "8h-22h"
git switch -q main
save "Add address" address.txt "12 Lê Lợi"
run git merge add-hours --no-edit
run git log --graph --format='%s (%D)'
run ls
echo "Số commit cha: $(git cat-file -p HEAD | grep -c ^parent)"
