source "$(dirname "$0")/lib.sh"
git init -q --bare -b main github.git
new_repo goc
save "Add tea to the menu" menu.txt "trà 30000"
save "Add coffee to the menu" menu.txt "trà 30000\ncà phê 25000"
git push -q ../github.git main
cd ..
run git clone github.git may-moi
run cd may-moi
run ls
run git log --oneline
run git remote
