source "$(dirname "$0")/lib.sh"
new_repo shop
save "Add menu" menu.txt "trà 30000"

echo "trà 35000" > menu.txt
run git stash push -q -m "tăng giá"
save "Lower price" menu.txt "trà 28000"

run git stash pop
run cat menu.txt
run git stash list

echo "trà 35000" > menu.txt
run git add menu.txt
run git stash drop -q
run git stash list
