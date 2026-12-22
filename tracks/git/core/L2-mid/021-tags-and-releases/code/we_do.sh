source "$(dirname "$0")/lib.sh"
new_repo shop
save "Add menu" menu.txt "trà"
git tag -a v1.4.2 -m "Bản 1.4.2"
save "feat: add coupon" coupon.txt "giảm"
save "fix: typo" menu.txt "trà sen"

run git log --format=%s v1.4.2..HEAD
run git tag -a v1.5.0 -m "Thêm mã giảm giá"
run git describe
