source "$(dirname "$0")/lib.sh"
git init -q --bare -b main server.git
new_repo lan
git remote add origin ../server.git
save "Add menu" menu.txt "trà"
git switch -q -c feature
save "Add cart" cart.txt "giỏ"
save "wip" cart.txt "giỏ hàng"
git push -q origin main feature

run git reset -q --soft HEAD~2
run git commit -q -m "Add cart"
run git push -q origin feature
run git push -q --force-with-lease origin feature
echo "--- Minh pushes to the same branch"
git clone -q -b feature ../server.git ../minh
(cd ../minh && save "Minh adds tests" test.txt "ok" && git push -q)
git commit -q --amend -m "Add shopping cart"
run git push -q --force-with-lease origin feature
