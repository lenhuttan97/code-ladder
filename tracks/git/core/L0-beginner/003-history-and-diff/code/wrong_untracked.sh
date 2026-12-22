source "$(dirname "$0")/lib.sh"
source "$here/shop.sh"
put gio-mo-cua.txt "8h-22h"
run git diff
run git status --short
