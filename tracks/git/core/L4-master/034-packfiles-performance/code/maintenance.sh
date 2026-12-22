source ./lib_big.sh
run git commit-graph write --reachable
run ls .git/objects/info
run git config set maintenance.auto false
run git maintenance run --task=gc --quiet
echo "loose left: $(kb count)"
