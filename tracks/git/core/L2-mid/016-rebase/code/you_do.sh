source "$(dirname "$0")/lib.sh"
new_repo shop
save "Add menu" menu.txt "trà 30000"
git switch -q -c feature
save "Raise price" menu.txt "trà 35000"
before="$(git rev-parse --short HEAD)"
git switch -q main
save "Rename drink" menu.txt "trà sen 30000"
git switch -q feature

git rebase -q main > /dev/null 2>&1 || true
run git status --short --branch
run git rebase --abort
echo "back to the same commit: $([[ $(git rev-parse --short HEAD) == "$before" ]] && echo yes)"
