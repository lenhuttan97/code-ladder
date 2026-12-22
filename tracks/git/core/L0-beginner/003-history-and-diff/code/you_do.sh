source "$(dirname "$0")/lib.sh"
source "$here/shop.sh"
put menu.txt "trà 35000\ncà phê 28000"
run git add menu.txt
put gio-mo-cua.txt "8h-22h"
run git status --short
run git diff --staged
