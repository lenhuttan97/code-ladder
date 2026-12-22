source ./lib_big.sh
disk() {
    git cat-file --batch-all-objects --batch-check='%(objecttype) %(objectsize:disk)' |
        awk '$1 == "blob" { sum += $2 } END { print int(sum / 1024) }'
}
echo "one version: $(($(wc -c < stock.txt) / 1024)) KB, 51 versions: $(($(wc -c < stock.txt) * 51 / 1024)) KB"
loose=$(disk)
echo "loose objects: $(kb count), blobs compressed one by one: more than $((loose / 100 * 100)) KB"
git gc -q
packed=$(disk)
echo "after gc: loose $(kb count), in pack $(kb in-pack), all blobs smaller than one plain version: $( ((packed < 110)) && echo yes || echo no)"
