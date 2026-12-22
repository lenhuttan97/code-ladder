source ./repo.inc
git init -q shop && cd shop
commit app.txt "v1" "Start"
commit .env "KEY=s3cret" "Add settings"
echo "found in $(git log --all --oneline -S's3cret' | wc -l) commit"
git reset -q --hard HEAD~1
echo "after reset, still readable: $(git show 'HEAD@{1}:.env')"
git reflog expire --expire=now --all && git gc -q --prune=now
git show 'HEAD@{1}:.env' 2> /dev/null || echo "gone from this clone"
