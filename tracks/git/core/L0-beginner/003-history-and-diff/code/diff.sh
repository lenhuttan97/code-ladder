source "$(dirname "$0")/lib.sh"
source "$here/shop.sh"
put menu.txt "trà 35000\ncà phê 25000\nnước cam 40000"
run git diff
run git add menu.txt
run git diff
run git diff --staged
