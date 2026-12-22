source "$(dirname "$0")/lib.sh"
new_repo app
save "Add files" a.txt "a"
save "Add b" b.txt "b"
echo "sửa a" >> a.txt
echo "sửa b" >> b.txt

run git stash push -q -m "chỉ file a" -- a.txt
run git status --short
run git stash branch try-a
run git branch --show-current
run git status --short
