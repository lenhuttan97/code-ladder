# module: build a repository with one big text file changed 50 times.
source ./lib.sh
new_repo shop
python3 -c '
import random
rng = random.Random(1)
print("\n".join(f"item {n} price {rng.randrange(10**6)}" for n in range(5000)))' > stock.txt
save "start"
for n in $(seq 1 50); do
    sed -i "${n}s/\$/ sold/" stock.txt
    save "sale $n"
done
kb() { echo "$(($(git count-objects -v | awk -v key="$1:" '$1 == key { print $2 }')))"; }
