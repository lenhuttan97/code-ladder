source ./lib.sh
new_repo shop
mkdir docs
printf 'tea\n' > menu.txt
printf 'open 8-17\n' > docs/hours.txt
save "first"
printf 'tea\ncoffee\n' > menu.txt
save "second"

for commit in HEAD~1 HEAD; do
    echo "== $commit"
    git ls-tree "$commit"
done
echo "objects: $(git cat-file --batch-all-objects --batch-check | wc -l)"
git cat-file --batch-all-objects --batch-check='%(objecttype)' | sort | uniq -c
