source ./lib.sh
new_repo shop
save "one" menu.txt 'tea'
save "two" menu.txt 'coffee'
show() { echo "$1: HEAD=$(git show HEAD:menu.txt) index=$(git show :menu.txt) file=$(cat menu.txt)"; }
for mode in soft mixed hard; do
    git reset -q --hard ORIG_HEAD 2> /dev/null || true
    git reset -q "--$mode" HEAD~1
    show "$mode"
done
