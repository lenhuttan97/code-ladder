source ./lib.sh
new_repo shop
save "base" price.py 'def price():\n    return 10'
git switch -q -c feature
save "use price" shop.py 'from price import price\nprint(price() * 2)'
git switch -q main
save "rename" price.py 'def unit_price():\n    return 10'
run git merge -q feature -m "merge feature"
{ python3 -B shop.py 2>&1 || true; } | tail -1 | sed "s# (.*##"
