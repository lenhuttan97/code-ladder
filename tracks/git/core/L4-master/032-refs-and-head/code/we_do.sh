source ./lib.sh
new_repo shop
save "one" menu.txt 'tea'
save "two" menu.txt 'coffee'
git update-ref refs/heads/backup "$(git rev-parse HEAD~1)"
git symbolic-ref HEAD refs/heads/backup
run git branch
run git status --short
