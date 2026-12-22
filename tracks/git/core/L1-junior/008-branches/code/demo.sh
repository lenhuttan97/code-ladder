source "$(dirname "$0")/lib.sh"
new_repo shop
save "Add menu" menu.txt "trà 30000"
run git switch -c add-cake
echo "bánh 45000" >> menu.txt
save "Add cake"
run git branch
run cat menu.txt
run git switch main
run cat menu.txt
run git log --all --format='%s (%D)'
