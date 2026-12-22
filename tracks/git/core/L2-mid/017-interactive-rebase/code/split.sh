source "$(dirname "$0")/lib.sh"
new_repo shop
save "Add menu" menu.txt "trà"
echo "giỏ" > cart.txt
echo "giảm 10%" > coupon.txt
save "Add cart and coupon"

run git log --oneline --stat -1
run git reset -q HEAD~1
run git add cart.txt
run git commit -q -m "Add cart"
run git add coupon.txt
run git commit -q -m "Add coupon"
run git log --oneline
