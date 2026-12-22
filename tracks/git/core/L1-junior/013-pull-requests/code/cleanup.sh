source "$(dirname "$0")/lib.sh"
source "$here/team.sh"
as minh
git switch -q -c add-milk
save "feat: add milk" milk.txt "sữa 25000"
git push -q -u origin add-milk
as lan
git fetch -q
git merge -q --no-ff --no-edit origin/add-milk
git push -q
git push -q origin --delete add-milk
as minh
run git switch -q main
run git pull -q --prune
run git branch -d add-milk
run git branch -a
