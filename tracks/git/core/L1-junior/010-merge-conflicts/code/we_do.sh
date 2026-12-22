source "$(dirname "$0")/lib.sh"
new_repo shop
save "Add hours" hours.txt "Mở cửa 8h\nĐóng cửa 22h"
git switch -q -c weekend
save "Close earlier" hours.txt "Mở cửa 8h\nĐóng cửa 21h"
git switch -q main
save "Open earlier" hours.txt "Mở cửa 7h\nĐóng cửa 22h"
run git merge -q weekend
printf '%s\n' "Mở cửa 7h" "Đóng cửa 21h" > hours.txt
run git add hours.txt
run git commit -q --no-edit
run git log --format=%s -1
run cat hours.txt
