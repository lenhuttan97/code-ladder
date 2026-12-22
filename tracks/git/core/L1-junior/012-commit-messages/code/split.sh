source "$(dirname "$0")/lib.sh"
new_repo shop
save "chore: add menu" menu.txt "trà 30000\n\n\n\n\n\n\n\nbánh 45000"
printf '%b\n' "trà 35000\n\n\n\n\n\n\n\nbánh mì 45000" > menu.txt
printf 'y\nn\n' | git add -p menu.txt >/dev/null
echo '$ git add -p menu.txt'
run git diff --staged -U0 --no-prefix
run git commit -q -m "fix: correct tea price"
run git commit -q -am "docs: rename cake item"
run git log --format=%s
