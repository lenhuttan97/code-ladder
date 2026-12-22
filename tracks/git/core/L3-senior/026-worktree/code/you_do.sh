source ./repo.inc
git init -q shop && cd shop
commit app.txt "price=10" "Start"
git tag v1
commit app.txt "price=12" "Change price"

git worktree add -q --detach ../shop-v1 v1
diff ../shop-v1/app.txt app.txt || true
echo "note" > ../shop-v1/notes.txt
git worktree remove ../shop-v1 2>&1 | sed "s#$work/##g" | cut -d, -f1 || true
git worktree remove --force ../shop-v1
git worktree list | wc -l
