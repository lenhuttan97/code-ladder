source ./repo.inc
git init -q shop && cd shop
commit app.txt "v1" "Start"

for task in search checkout; do
    git worktree add -q -b "agent/$task" "../shop-$task"
done
( cd ../shop-search && commit search.txt "search" "Add search" ) &
( cd ../shop-checkout && commit checkout.txt "checkout" "Add checkout" ) &
wait

for task in search checkout; do
    git merge -q --no-ff "agent/$task" -m "Merge agent/$task"
    git worktree remove "../shop-$task"
    git branch -q -d "agent/$task"
done
ls
git worktree list | wc -l
