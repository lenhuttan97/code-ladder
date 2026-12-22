source ./lib.sh
new_repo shop
save "one" menu.txt 'tea'
git switch -q -c feature
where() { echo "$1: HEAD=$(cat .git/HEAD) main=$(cut -c1-7 .git/refs/heads/main) feature=$(cut -c1-7 .git/refs/heads/feature)"; }
where "switch"
save "two" menu.txt 'coffee'
where "commit"
git reset -q --soft main
where "reset "
git switch -q --detach main
where "detach"
