source "$(dirname "$0")/lib.sh"
new_repo shop
save "Add menu" menu.txt "trà 30000\nbánh 45000"

echo "sữa 25000" >> menu.txt
run git status --short
run git stash push -m "thêm sữa"
run git status --short
run cat menu.txt

save "Fix cake price" price-note.txt "bánh 40000"

run git stash list
run git stash pop -q
run git status --short
run tail -1 menu.txt
