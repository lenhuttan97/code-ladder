source "$(dirname "$0")/lib.sh"
git init -q --bare -b main github.git
new_repo quan-nuoc
save "Add tea to the menu" menu.txt "trà 30000"
save "Add coffee to the menu" menu.txt "trà 30000\ncà phê 25000"
run git remote add origin ../github.git
run git remote -v
run git push -u origin main
run git status
put menu.txt "trà 35000\ncà phê 25000"
run git add menu.txt
run git commit -q -m "Raise the tea price"
run git status
run git push -q
run git status
