source ./repo.inc
git init -q shop && cd shop
commit app.txt "v1" "Start"

git switch -q -c add-search
commit search.txt "search" "Add search box"
git switch -q main
git merge -q --no-ff add-search -m "Merge add-search (#1)"
git branch -q -d add-search

git log --oneline --graph --format='%s'
