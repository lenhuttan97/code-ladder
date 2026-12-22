source ./repo.inc
source "$here/server.inc"

commit app.py 'print("v2")' "feat: v2"
echo "1. $(push origin main)"

git commit -q --amend -m "feat: v2" -m "Reviewed-by: Lan"
echo "2. $(push origin main)"

git commit -q --amend -m "feat: v2" -m "Reviewed-by: Minh"
echo "3. $(push origin main | sed 's/.*main -> main/accepted/')"

git commit -q --amend -m "feat: rewritten" -m "Reviewed-by: Minh"
echo "4. $(push --force origin main)"

git reset -q --hard origin/main
commit app.py 'print("v3"' "feat: broken"
git commit -q --amend -m "feat: broken" -m "Reviewed-by: Minh"
echo "5. $(push origin main | sed -E 's/on [0-9a-f]+/on <commit>/')"
echo "6. $(push origin --delete main)"
