source "$(dirname "$0")/lib.sh"
new_repo shop
save "Add menu" menu.txt "trà"

run git tag nhap
run git tag -a v1.0.0 -m "Bản đầu tiên"
run git cat-file -t nhap
run git cat-file -t v1.0.0
run git tag v1.0.0
run git switch v1.0.0
