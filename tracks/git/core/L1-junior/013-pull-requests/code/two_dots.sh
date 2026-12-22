source "$(dirname "$0")/lib.sh"
new_repo shop
save "chore: add menu" menu.txt "trà 30000"
git switch -q -c add-milk
save "feat: add milk" milk.txt "sữa 25000"
git switch -q main
save "docs: add address" address.txt "12 Lê Lợi"
run git diff --stat main add-milk
run git diff --stat main...add-milk
