source "$(dirname "$0")/lib.sh"
source "$here/team.sh"
as minh
run git switch -q -c add-milk
save "feat: add milk" menu.txt "trà 30000\nsữa 25000"
run git push -q -u origin add-milk
run git log --format=%s origin/main..add-milk
run git diff --stat origin/main...add-milk
echo "# after review"
save "fix: correct milk price" menu.txt "trà 30000\nsữa 28000"
run git push -q
run git log --format=%s origin/main..origin/add-milk
