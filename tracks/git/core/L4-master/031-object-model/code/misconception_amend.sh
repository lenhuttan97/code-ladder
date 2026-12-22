source ./lib.sh
new_repo shop
save "add menu" menu.txt 'tea'
before=$(git rev-parse HEAD)
tick
git commit -q --amend -m "add the menu"
echo "before $before"
echo "after  $(git rev-parse HEAD)"
echo "same tree: $([[ $(git rev-parse "$before^{tree}") == $(git rev-parse 'HEAD^{tree}') ]] && echo yes)"
echo "old commit still readable: $(git log -1 --format=%s "$before")"
