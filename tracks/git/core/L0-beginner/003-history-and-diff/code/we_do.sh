source "$(dirname "$0")/lib.sh"
source "$here/shop.sh"
run git diff HEAD~2 HEAD
run git log --format='%h %an: %s'
