source "$(dirname "$0")/lib.sh"
source "$here/team.sh"
as minh
git switch -q -c add-milk
save "Add milk" milk.txt "sữa 25000"
run git push -q -u origin add-milk
as lan
run git branch -r
run git fetch -q
run git branch -r
run git switch add-milk
run ls
