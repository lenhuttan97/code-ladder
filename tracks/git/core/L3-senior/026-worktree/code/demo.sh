source ./repo.inc
git init -q shop && cd shop
commit app.txt "v1" "Start"
git switch -q -c add-search
echo "half done" >> app.txt

git worktree add -q -b hotfix ../shop-hotfix main
cd ../shop-hotfix
commit app.txt "fixed" "Fix price"
cd ../shop

echo "unfinished work is untouched: $(git status --short)"
git worktree list | sed "s#$work/##g"
echo "hotfix is visible here: $(git log -1 --format=%s hotfix)"
