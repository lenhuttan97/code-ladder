source "$(dirname "$0")/lib.sh"
git init -q --bare -b main github.git
new_repo nhat-ky
save "Add day 1" ngay-1.txt "học git init"
run git remote add origin ../github.git
run git push -q -u origin main
put ngay-2.txt "học git push"
run git add ngay-2.txt
run git commit -q -m "Add day 2"
run git log --oneline origin/main
run git push -q
run git log --oneline origin/main
