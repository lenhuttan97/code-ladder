source "$(dirname "$0")/lib.sh"
new_repo shop
save "Add menu" menu.txt "trà 30000"
git switch -q -c feature
save "Raise price" menu.txt "trà 35000"
git switch -q main
save "Rename drink" menu.txt "trà sen 30000"
git switch -q feature

run git rebase main
run cat menu.txt

echo "trà sen 35000" > menu.txt
run git add menu.txt
run git rebase --continue
run git log --oneline
