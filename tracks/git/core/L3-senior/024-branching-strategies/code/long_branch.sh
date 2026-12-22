source ./repo.inc
git init -q shop && cd shop
printf 'price = 10\ntax = 1\nship = 5\n' > config.txt
git add config.txt && git commit -q -m "Start"

git switch -q -c rewrite-config
sed -i 's/price = 10/price = 12/; s/ship = 5/ship = 6/' config.txt
git commit -q -am "Rewrite prices"
git switch -q main
sed -i 's/price = 10/price = 11/' config.txt && git commit -q -am "Raise price"
sed -i 's/ship = 5/ship = 4/' config.txt && git commit -q -am "Cheaper shipping"

echo "main moved $(git rev-list --count rewrite-config..main) commits ahead"
git merge rewrite-config 2>&1 | tail -1 || true
echo "conflict blocks: $(grep -c '<<<<<<<' config.txt)"
