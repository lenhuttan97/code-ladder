source "$(dirname "$0")/lib.sh"
new_repo quan-nuoc
save "Add tea to the menu" menu.txt "trà 30000"
put menu.txt "trà 30000\ncà phê 25000"
put gio-mo-cua.txt "8h-22h"
run git status --short
run git add menu.txt
run git status --short
run git commit -m "Add coffee to the menu"
run git status --short
