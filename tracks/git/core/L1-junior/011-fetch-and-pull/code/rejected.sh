source "$(dirname "$0")/lib.sh"
source "$here/team.sh"
as minh
save "Add hours" hours.txt "8h-22h"
git push -q
as lan
save "Add address" address.txt "12 Lê Lợi"
echo '$ git push'
git push 2>&1 | grep -vE '^(hint|To )' | sed 's/^error: failed to push some refs to .*/error: failed to push some refs/' || true
echo "\$ git pull -q"; git pull -q 2>&1 | grep -v "^hint" || true
run git pull -q --rebase
run git push -q
run git log --format='%an: %s'
