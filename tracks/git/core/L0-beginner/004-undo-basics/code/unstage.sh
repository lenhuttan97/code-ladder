source "$(dirname "$0")/lib.sh"
source "$here/shop.sh"
put menu.txt "trà 35000\ncà phê 28000"
put nhap.txt "ghi chú riêng"
run git add menu.txt nhap.txt
run git status --short
run git restore --staged nhap.txt
run git status --short
run cat nhap.txt
