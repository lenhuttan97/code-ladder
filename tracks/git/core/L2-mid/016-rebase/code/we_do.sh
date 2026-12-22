source "$(dirname "$0")/lib.sh"
git init -q --bare -b main server.git
new_repo lan
git remote add origin ../server.git
save "Add menu" menu.txt "trà"
git push -q -u origin main

git clone -q ../server.git ../minh
cd ../minh
save "Minh fixes typo" readme.txt "tiệm trà"
git push -q
cd ../lan
save "Lan adds cart" cart.txt "giỏ"

run git push
run git pull -q --rebase
run git push -q
run git log --oneline --graph
