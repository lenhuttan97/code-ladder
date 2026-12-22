source ./lib.sh
new_repo shop
save "base" menu.txt 'tea 10'
git switch -q -c feature
save "12" menu.txt 'tea 12'
git switch -q main
save "15" menu.txt 'tea 15'
git config merge.conflictStyle zdiff3
run git merge feature
run git ls-files --stage
echo "1 base:   $(git show :1:menu.txt)"
echo "2 ours:   $(git show :2:menu.txt)"
echo "3 theirs: $(git show :3:menu.txt)"
run cat menu.txt
