source "$(dirname "$0")/lib.sh"
new_repo shop
save "Add price" price.py "price = 30000"
git switch -q -c raise-price
save "Raise price" price.py "price = 35000"
git switch -q main
save "Lower price" price.py "price = 25000"
git merge -q raise-price >/dev/null 2>&1 || true
run git diff --check
run git add price.py
run git commit -q --no-edit
echo '$ python3 price.py'
python3 price.py 2>&1 | tail -1 || true
