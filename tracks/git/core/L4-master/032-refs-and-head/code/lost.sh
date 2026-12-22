source ./lib.sh
new_repo shop
save "one" menu.txt 'tea'
git switch -q --detach
save "work on nothing" menu.txt 'coffee'
git switch -q main 2> /dev/null
run git log --oneline --all
run git reflog
git branch rescue 'HEAD@{1}'
run git log --oneline rescue
