source ./lib.sh
new_repo shop
save "add menu" menu.txt 'tea'
git branch feature
git tag v1
tick; git tag -a v2 -m "second release"

run cat .git/HEAD
run cat .git/refs/heads/main
run cat .git/refs/heads/feature
echo "tag v1 -> $(git cat-file -t "$(cat .git/refs/tags/v1)")"
echo "tag v2 -> $(git cat-file -t "$(cat .git/refs/tags/v2)")"
