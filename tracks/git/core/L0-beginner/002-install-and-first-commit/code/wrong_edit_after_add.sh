source "$(dirname "$0")/lib.sh"
new_repo quan-nuoc
put menu.txt "trà 30000"
run git add menu.txt
put menu.txt "trà 35000"
run git commit -m "Add tea to the menu"
run git status --short
run git show HEAD:menu.txt
run cat menu.txt
