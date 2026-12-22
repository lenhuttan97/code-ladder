source "$(dirname "$0")/lib.sh"
source "$here/shop.sh"
build_history

git bisect start HEAD HEAD~8 > /dev/null 2>&1
for attempt in 1 2 3; do
    result="$(bash total.sh 100 3)"
    verdict=good
    [[ "$result" == 300 ]] || verdict=bad
    echo "at '$(git log -1 --format=%s)' total is $result: git bisect $verdict"
    git bisect "$verdict" | sed -n '1s|^|  |p'
done
git bisect reset > /dev/null 2>&1
