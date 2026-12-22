source "$(dirname "$0")/lib.sh"
source "$here/shop.sh"
put menu.txt "xóa nhầm hết"
run git add menu.txt
run git restore menu.txt
run cat menu.txt
run git status --short
