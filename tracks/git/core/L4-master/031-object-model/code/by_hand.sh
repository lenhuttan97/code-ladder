source ./lib.sh
new_repo shop
printf 'tea\n' > menu.txt

blob=$(git hash-object -w menu.txt)
git update-index --add --cacheinfo 100644 "$blob" menu.txt
tree=$(git write-tree)
echo "tree   $tree"
git cat-file -p "$tree"

tick
commit=$(echo "add menu" | git commit-tree "$tree")
echo "commit $commit"
git cat-file -p "$commit"

git update-ref refs/heads/main "$commit"
run git log --oneline --stat
