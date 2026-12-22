source "$(dirname "$0")/lib.sh"
source "$here/shop.sh"
build_history
save "Indent file" total.sh '  price=$(($1 / 7 * 7))\n  quantity=$2\n  echo $((price * quantity))'

run git blame -s total.sh
run git blame -s -w total.sh
run git log --oneline -S'/ 7' -- total.sh
run git log --oneline -L1,1:total.sh -s
