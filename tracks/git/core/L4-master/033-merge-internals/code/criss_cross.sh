source ./lib.sh
new_repo shop
save "base" a.txt 'a'
git branch feature
save "main 1" b.txt 'b'
git switch -q feature
save "feature 1" c.txt 'c'
git branch old-feature
tick; git merge -q main -m "main into feature"
git switch -q main
tick; git merge -q old-feature -m "feature into main"
echo "merge bases:"
git merge-base --all main feature | while read -r id; do git log -1 --format='  %s' "$id"; done | sort
