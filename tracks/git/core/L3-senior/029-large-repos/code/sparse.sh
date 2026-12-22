source ./repo.inc
source "$here/monorepo.inc"
git clone -q --sparse mono work && cd work
git sparse-checkout set apps/api
find . -path ./.git -prune -o -type f -print | sort
echo "commits still complete: $(git rev-list --count HEAD)"
git ls-files | wc -l
