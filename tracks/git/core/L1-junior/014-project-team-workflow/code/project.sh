source "$(dirname "$0")/lib.sh"
source "$here/team.sh"
as minh
printf '%s\n' '.env' > .gitignore
save "chore: ignore local settings"
git push -q
echo "SECRET=1" > .env
run git switch -q -c feat/hours
save "feat: add opening hours" menu.txt "Mở cửa 8h\ntrà 30000"
run git push -q -u origin feat/hours
as lan
run git pull -q
run git switch -q -c fix/tea-price
save "fix: correct tea price" menu.txt "trà 35000"
run git push -q -u origin fix/tea-price
echo "# merge the first pull request"
git switch -q main
git merge -q --no-ff -m "Merge pull request #1 from minh/feat/hours" origin/feat/hours 2>/dev/null || { git fetch -q; git merge -q --no-ff -m "Merge pull request #1 from minh/feat/hours" origin/feat/hours; }
git push -q
run git switch -q fix/tea-price
run git merge -q main
run git status --short
printf '%s\n' "Mở cửa 8h" "trà 35000" > menu.txt
run git add menu.txt
run git commit -q --no-edit
run git push -q
echo "# merge the second pull request"
git switch -q main
git merge -q --no-ff -m "Merge pull request #2 from lan/fix/tea-price" fix/tea-price
git push -q
as minh
run git switch -q main
run git pull -q
run cat menu.txt
run git log --first-parent --format=%s
run git ls-files
