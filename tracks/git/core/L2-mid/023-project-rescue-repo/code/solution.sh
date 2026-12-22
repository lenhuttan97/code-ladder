source "$(dirname "$0")/lib.sh"
source "$here/broken_repo.sh"
build_broken_repo

echo "== 0. keep a way back"
run git branch backup

echo "== 1. two commits belong on their own branch"
run git branch loyalty
run git reset -q --hard HEAD~2
run git log --oneline -1

echo "== 2. find the deleted branch"
echo '$ git reflog --format="%h %gs" | grep coupon'
git reflog --format="%h %gs" | grep coupon | head -3
coupon="$(git reflog --format='%h %gs' | awk '/commit: Add coupon/ {print $1}')"
run git branch coupon "$coupon"

echo "== 3. which commit broke the total?"
cat > "$work/check.sh" <<'CHECK'
[[ "$(bash total.sh 100 3)" == 300 ]]
CHECK
git bisect start main v1.0.0 > /dev/null 2>&1
git bisect run bash "$work/check.sh" | grep "first bad"
bad="$(git rev-parse --short refs/bisect/bad)"
git bisect reset > /dev/null 2>&1
run git revert --no-edit "$bad"
run bash total.sh 100 3

echo "== 4. the forgotten stash"
run git stash pop -q
run git commit -q -m "Add contact"

echo "== done"
run git log --oneline --graph --all --decorate --exclude=refs/heads/backup
echo "== check"
bash "$here/verify.sh"
