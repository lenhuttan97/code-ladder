source ./lib.sh
new_repo shop
save "base" menu.txt 'tea 10'
git switch -q -c clean
save "add hours" hours.txt '8-17'
git switch -q -c clash main
save "12" menu.txt 'tea 12'
git switch -q main
save "15" menu.txt 'tea 15'
for branch in clean clash; do
    if git merge-tree --write-tree --name-only main "$branch" > ../result; then echo "$branch: merges cleanly"
    else echo "$branch: conflict in $(sed -n 2p ../result)"; fi
done
run git status --short
