source ./lib.sh
new_repo shop
save "add menu" menu.txt 'tea\ncoffee\njuice'
git mv menu.txt drinks.txt
save "rename menu"
run git ls-tree HEAD~1
run git ls-tree HEAD
run git show --stat --format=%s HEAD
