source ./lib_big.sh
git gc -q
echo "size of the file and what the pack stores for it:"
for commit in HEAD HEAD~1 HEAD~50; do
    printf '%-8s ' "$commit"
    git rev-parse "$commit:stock.txt" | git cat-file --batch-check='%(objectsize) bytes, stored %(objectsize:disk)' |
        awk '{ print $1, $2, ($4 > 10000 ? "stored whole" : "stored as a small delta") }'
done
