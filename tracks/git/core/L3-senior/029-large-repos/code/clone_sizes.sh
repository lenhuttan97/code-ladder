source ./repo.inc
source "$here/monorepo.inc"
url="file://$work/mono"
git clone -q "$url" full
git clone -q --depth 1 "$url" shallow
git clone -q --filter=blob:none "$url" partial
for kind in full shallow partial; do
    echo "$kind: about $(size $kind), $(git -C $kind rev-list --count HEAD) commits"
done
