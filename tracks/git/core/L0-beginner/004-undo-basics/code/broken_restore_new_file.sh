source "$(dirname "$0")/lib.sh"
source "$here/shop.sh"
put nhap.txt "ghi chú riêng"
run git restore nhap.txt
