source "$(dirname "$0")/lib.sh"
new_repo shop
save "Add menu" menu.txt "trà"

echo "chỉ sửa, chưa add" >> menu.txt
echo "đã add nhưng chưa commit" > notes.txt
run git add notes.txt
run git reset -q --hard
run cat menu.txt
run ls
blob="$(git fsck --lost-found 2> /dev/null | awk '/blob/ {print $3}')"
echo "blob found: ${blob:0:7}"
run git show "$blob"
