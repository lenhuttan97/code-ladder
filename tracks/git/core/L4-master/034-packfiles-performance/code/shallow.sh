source ./lib_big.sh
cd ..
git clone -q "file://$PWD/shop" full
git clone -q --depth 1 "file://$PWD/shop" shallow
git -C shop config uploadpack.allowFilter true
git clone -q --filter=blob:none "file://$PWD/shop" partial
for copy in full shallow partial; do
    blobs=$(git -C "$copy" cat-file --batch-all-objects --batch-check="%(objecttype)" --unordered 2> /dev/null | grep -c blob)
    echo "$copy: $(git -C "$copy" rev-list --count HEAD) commits, $blobs file versions stored"
done
