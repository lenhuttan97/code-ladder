source ./repo.inc
source "$here/monorepo.inc"
cd mono
git rev-list --objects --all \
    | git cat-file --batch-check='%(objecttype) %(objectsize) %(rest)' \
    | awk '$1 == "blob" {size[$3] += $2; count[$3]++} END {for (f in size) print size[f], count[f] " versions", f}' \
    | sort -rn | head -2
