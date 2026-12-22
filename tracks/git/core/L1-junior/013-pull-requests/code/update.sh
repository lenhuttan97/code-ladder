source "$(dirname "$0")/lib.sh"
source "$here/team.sh"
as minh
git switch -q -c add-milk
save "feat: add milk" milk.txt "sữa 25000"
git push -q -u origin add-milk
as lan
save "docs: add address" address.txt "12 Lê Lợi"
git push -q
as minh
run git fetch -q
run git log --format=%s add-milk..origin/main
run git merge -q --no-edit origin/main
run git push -q
run git diff --stat origin/main...add-milk
