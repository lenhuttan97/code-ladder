source "$(dirname "$0")/lib.sh"
new_repo shop
save "Add notes" notes.txt "cũ"
git switch -q -c theirs-wins
save "Rewrite notes" notes.txt "bản mới của nhánh"
git switch -q main
save "Edit notes" notes.txt "bản của main"
run git merge -q theirs-wins
run git checkout --theirs notes.txt
run cat notes.txt
run git add notes.txt
run git commit -q --no-edit
run git status --short
