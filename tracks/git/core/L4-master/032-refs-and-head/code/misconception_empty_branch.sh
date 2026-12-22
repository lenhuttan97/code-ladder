source ./lib.sh
new_repo shop
run cat .git/HEAD
run ls .git/refs/heads
run git branch feature
