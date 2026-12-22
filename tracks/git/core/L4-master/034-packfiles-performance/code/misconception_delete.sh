source ./lib.sh
new_repo shop
save "code" app.py 'print("hi")'
head -c 3000000 /dev/zero | openssl enc -aes-128-ctr -K 00000000000000000000000000000000 -iv 00000000000000000000000000000000 > video.bin
save "add video"
git rm -q video.bin
save "remove video"
git gc -q
echo "working files: $(du -cb app.py | tail -1 | cut -f1) bytes"
echo "history over 2 MB: $(($(git count-objects -v | awk '/size-pack/ { print $2 }') > 2000))"
echo "biggest objects:"
git rev-list --objects --all |
    git cat-file --batch-check='%(objectsize) %(objecttype) %(rest)' | sort -rn | head -2
