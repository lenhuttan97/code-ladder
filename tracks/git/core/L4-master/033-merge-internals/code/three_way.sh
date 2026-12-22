source ./lib.sh
new_repo shop
save "base" menu.txt 'tea 10\nmilk 15\ncoffee 20\ncake 30\njuice 25'
git switch -q -c feature
save "raise tea" menu.txt 'tea 12\nmilk 15\ncoffee 20\ncake 30\njuice 25'
git switch -q main
save "raise juice" menu.txt 'tea 10\nmilk 15\ncoffee 20\ncake 30\njuice 28'

base=$(git merge-base main feature)
echo "base: $(git log -1 --format=%s "$base")"
paste <(git show "$base":menu.txt) <(git show main:menu.txt) <(git show feature:menu.txt)
run git merge feature -m "merge feature"
run cat menu.txt
run git log --oneline --graph
