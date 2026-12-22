source ./lib.sh
new_repo shop
save "base" menu.txt 'tea'
git switch -q -c feature
save "add map" map.txt 'map'
git switch -q main
save "add hours" hours.txt '8-17'
git switch -q feature
old=$(git rev-parse HEAD)
echo "before: $(git log --format=%s | paste -sd, -)"
tick; git rebase -q main
echo "after:  $(git log --format=%s | paste -sd, -)"
echo "same commit id: $([[ $old == $(git rev-parse HEAD) ]] && echo yes || echo no)"
echo "same change: $([[ $(git show "$old" | git patch-id | cut -c1-40) == $(git show HEAD | git patch-id | cut -c1-40) ]] && echo yes || echo no)"
echo "old commit still there: $(git log -1 --format=%s "$old")"
