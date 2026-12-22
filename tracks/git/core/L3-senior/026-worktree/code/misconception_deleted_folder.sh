source ./repo.inc
git init -q shop && cd shop
commit app.txt "v1" "Start"
git worktree add -q -b hotfix ../shop-hotfix
rm -rf ../shop-hotfix
git worktree list | sed "s#$work/##g"
git branch -D hotfix 2>&1 | sed "s#$work/##g" || true
git worktree prune
git branch -D hotfix | cut -d' ' -f1-3
