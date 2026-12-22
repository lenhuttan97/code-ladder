source "$(dirname "$0")/lib.sh"
new_repo shop
save "Add menu" menu.txt "trà 30000"
echo "sữa 25000" >> menu.txt
run git status --short
run git switch -c add-milk
tick
git commit -q -am "Add milk"
run git log --all --format='%s (%D)'
