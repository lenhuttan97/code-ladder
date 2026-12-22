source "$(dirname "$0")/lib.sh"
git init -q --bare -b main server.git
new_repo shop
git remote add origin ../server.git
save "Add menu" menu.txt "trà"
save "Add cart" cart.txt "giỏ"

run git tag -a v1.0.0 -m "Bản đầu tiên"
save "Fix price" menu.txt "trà 30000"
run git tag -a v1.0.1 -m "Sửa giá"

run git tag --list "v1.*" -n1
run git push -q origin main
run git ls-remote --tags origin
run git push -q origin v1.0.0 v1.0.1
echo '$ git ls-remote --tags origin | grep -v "\^{}"'
git ls-remote --tags origin | grep -v '\^{}' | cut -f2
