source "$(dirname "$0")/lib.sh"
source "$here/shop.sh"
put menu.txt "trà 3500"
run git status --short
run git diff
run git restore menu.txt
run git status --short
run cat menu.txt
