source "$(dirname "$0")/lib.sh"
new_repo app
save "Add page" page.txt "xin chào"

echo "đang viết dở" >> page.txt
run git stash push -q -m "trang mới"
run git switch -q -c fix-title
save "Fix title" title.txt "Tiệm trà"
run git switch -q main
run git stash pop -q
run git status --short --branch
