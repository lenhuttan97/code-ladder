source "$(dirname "$0")/lib.sh"
new_repo shop
save "Add menu" menu.txt "trà"
git tag -a v1.0.0 -m "Bản đầu tiên"
save "feat: add cart" cart.txt "giỏ"
save "fix: wrong price" menu.txt "trà 30000"

run git describe
run git log --oneline v1.0.0..HEAD
run git show --no-patch --format=%s v1.0.0
