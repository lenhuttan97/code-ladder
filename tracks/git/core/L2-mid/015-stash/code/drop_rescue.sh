source "$(dirname "$0")/lib.sh"
new_repo app
save "Add file" a.txt "một"
echo "hai" >> a.txt
run git stash push -q -m "quan trọng"
run git stash drop
lost="$(git fsck --no-reflogs --lost-found 2> /dev/null | awk '/commit/ {print $3}')"
echo "id found by fsck: ${lost:0:7}"
run git stash apply -q "$lost"
run git diff --stat
