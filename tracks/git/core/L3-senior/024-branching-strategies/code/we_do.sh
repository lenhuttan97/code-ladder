source ./repo.inc
git init -q lib && cd lib
commit lib.txt "1.0" "Release 1.0" && git tag v1.0
commit lib.txt "2.0 work" "Start 2.0"

git switch -q -c support/1.x v1.0
commit lib.txt "security fix" "Fix security bug" && git tag v1.0.1
git switch -q main
git cherry-pick -x support/1.x > /dev/null 2>&1 || { printf '1.0\n2.0 work\nsecurity fix\n' > lib.txt; git add lib.txt; git -c core.editor=true cherry-pick --continue > /dev/null; }

git log --format='%s' main
echo "--- v1.0.1"
git log --format='%s' v1.0.1
