source "$(dirname "$0")/lib.sh"
git init -q --bare -b main server.git
new_repo lan
git remote add origin ../server.git
save "Add menu" menu.txt "trà"
git switch -q -c feature
save "Add cart" cart.txt "giỏ"
git push -q origin main feature

git clone -q ../server.git ../minh
cd ../minh
git switch -q feature
save "Minh adds coupon" coupon.txt "giảm 10%"

cd ../lan
git switch -q main
save "Fix typo" readme.txt "tiệm trà"
git switch -q feature
git rebase -q main
tick
git push -q --force origin feature

cd ../minh
echo "Minh pulls after Lan rewrote the branch:"
tick
git pull -q --no-rebase --no-edit
echo "\$ git log --format=%s"
git log --format=%s | sed "s# of .*server##"
