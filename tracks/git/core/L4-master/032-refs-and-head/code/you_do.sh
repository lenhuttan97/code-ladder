source ./lib.sh
new_repo shop
save "one" menu.txt 'tea'
git branch a; git branch b
git pack-refs --all
echo "1. loose branch files: $(find .git/refs/heads -type f | wc -l)"
grep -c refs/heads .git/packed-refs
save "two" menu.txt 'coffee'
echo "2. after a commit: $(find .git/refs/heads -type f)"
