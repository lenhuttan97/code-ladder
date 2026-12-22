source "$(dirname "$0")/lib.sh"
new_repo shop
save "Add menu" menu.txt "trà 30000"

echo "nháp" > draft.txt
run git stash push
run git stash push -u -q -m "file nháp"
run ls
run git stash show --include-untracked --stat
