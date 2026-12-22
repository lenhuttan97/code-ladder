source "$(dirname "$0")/lib.sh"
new_repo blog
save "First post" one.txt "một"
git switch -q -c second
save "Second post" two.txt "hai"
git switch -q main
git switch -q -c third
save "Third post" three.txt "ba"
git switch -q main
run git merge -q second
run git merge -q --no-edit third
run git log --graph --format=%s
run ls
