source ./repo.inc
git init -q shop && cd shop
printf 'def price():\n    return 10\n' > price.py
printf 'from price import price\nassert price() == 10\n' > test_price.py
git add . && git commit -q -m "Start"

git switch -q -c rename-function
sed -i 's/price()/get_price()/' price.py && sed -i 's/import price/import get_price/; s/price() ==/get_price() ==/' test_price.py
git commit -q -am "Rename price to get_price"

git switch -q -c add-total main
printf 'from price import price\nassert price() * 2 == 20\n' > test_total.py
git add . && git commit -q -m "Add total"

check() { for test in test_*.py; do python3 -B "$test" 2> /dev/null || { echo "red"; return; }; done; echo "green"; }
for branch in rename-function add-total; do git switch -q "$branch"; echo "$branch alone: $(check)"; done
git switch -q main && git merge -q rename-function && git merge -q add-total -m "Merge add-total"
echo "both on main, no text conflict: $(check)"
