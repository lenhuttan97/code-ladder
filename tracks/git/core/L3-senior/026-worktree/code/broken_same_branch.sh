source ./repo.inc
git init -q shop && cd shop
commit app.txt "v1" "Start"
git worktree add ../copy main 2>&1 | tail -1 | sed "s#$work/##g"
exit 1
