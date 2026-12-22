source "$(dirname "$0")/lib.sh"
new_repo shop
save "Add menu" menu.txt "trà 30000"
git switch -q -c sale
save "Lower price" menu.txt "trà 25000"
git switch -q main
echo "trà 32000" > menu.txt
run git switch sale
run cat menu.txt
run git branch --show-current
