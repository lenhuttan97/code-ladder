source "$(dirname "$0")/lib.sh"
new_repo nhat-ky
put ngay-1.txt "học git init"
put ngay-2.txt "học git add"
run git add ngay-1.txt
run git commit -m "Add day 1"
run git add ngay-2.txt
run git commit -m "Add day 2"
run git log --oneline
run git status --short
