source "$(dirname "$0")/lib.sh"
source "$here/shop.sh"
put gio-mo-cua.txt "8h-22h"
put dia-chi.txt "12 Hàng Bài"
run git add gio-mo-cua.txt
run git commit -q -m "Add hours and address"
run git status --short
run git add dia-chi.txt
run git commit -q --amend --no-edit
run git status --short
run git show --stat --format=%s HEAD
