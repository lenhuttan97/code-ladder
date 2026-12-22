source ./repo.inc
git init -q shop && cd shop
commit app.txt "v1" "Start"
git tag v1.0
git switch -q -c develop
commit search.txt "search" "Add search box"

git switch -q -c release/1.1
commit version.txt "1.1" "Prepare 1.1"
git switch -q main
git merge -q --no-ff release/1.1 -m "Release 1.1"
git tag v1.1
git switch -q develop
git merge -q --no-ff release/1.1 -m "Bring release fixes back"

git switch -q -c hotfix/1.1.1 v1.1
commit app.txt "fix price" "Fix price"
git switch -q main
git merge -q --no-ff hotfix/1.1.1 -m "Release 1.1.1"
git tag v1.1.1

echo "main has the fix:    $(git branch --contains hotfix/1.1.1 --format='%(refname:short)' | grep -cx main)"
echo "develop has the fix: $(git branch --contains hotfix/1.1.1 --format='%(refname:short)' | grep -cx develop || true)"
