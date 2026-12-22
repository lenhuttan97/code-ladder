source "$(dirname "$0")/lib.sh"
new_repo shop
save "Add menu" menu.txt "trà 3000"
git tag -a v1.0.0 -m "Bản đầu tiên"
save "Start version 2" v2.txt "dở dang"

run git switch -q -c hotfix-1.0 v1.0.0
save "Fix price" menu.txt "trà 30000"
run git tag -a v1.0.1 -m "Sửa giá"
run git log --oneline --graph --all
run git show v1.0.1:menu.txt
