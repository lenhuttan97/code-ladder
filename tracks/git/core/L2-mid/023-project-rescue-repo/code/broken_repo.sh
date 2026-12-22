# module: builds the damaged repository used by the exercise and the solution
build_broken_repo() {
    new_repo shop
    save "Add total" total.sh 'echo $(($1 * $2))'
    save "Add menu" menu.txt "trà 30000"
    git tag -a v1.0.0 -m "Bản tốt"
    save "Add opening hours" hours.txt "8h-22h"
    save "Clean up total" total.sh 'echo $(($1 + $2))'
    save "Update menu" menu.txt "trà 30000\nbánh 45000"
    save "Add address" address.txt "12 Lê Lợi"

    save "Start loyalty points" points.txt "nháp"
    save "Finish loyalty points" points.txt "điểm thưởng"

    git switch -q -c coupon HEAD~2
    save "Add coupon" coupon.txt "giảm 10%"
    git switch -q main
    git branch -q -D coupon

    echo "số điện thoại 0901" > contact.txt
    git add contact.txt
    git stash push -q -m "liên hệ"
}
