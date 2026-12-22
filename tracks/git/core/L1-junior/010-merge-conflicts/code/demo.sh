source "$(dirname "$0")/lib.sh"
new_repo shop
save "Add menu" menu.txt "trà 30000\nbánh 45000"
git switch -q -c raise-price
save "Raise tea price" menu.txt "trà 35000\nbánh 45000"
git switch -q main
save "Rename tea" menu.txt "trà đào 30000\nbánh 45000"
run git merge raise-price
run git status --short
run cat menu.txt
printf '%s\n' "trà đào 35000" "bánh 45000" > menu.txt
run git diff --check
run git add menu.txt
run git commit -q --no-edit
run git log --graph --format=%s
run cat menu.txt
