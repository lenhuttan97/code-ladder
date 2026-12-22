source ./lib.sh
new_repo shop
save "base" menu.txt 'tea'
git switch -q -c feature
save "add coffee" coffee.txt 'coffee 20'
git switch -q main
save "other work" hours.txt '8-17'
tick; git merge -q feature -m "merge feature"
tick; git revert --no-edit -m 1 HEAD > /dev/null
run git merge feature
run ls
tick; git revert --no-edit HEAD > /dev/null
echo "after reverting the revert:"
run ls
