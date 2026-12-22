source ./lib.sh
new_repo shop
printf 'tea\n' > menu.txt
run git hash-object -w menu.txt
run find .git/objects -type f
run git cat-file -t a01ebc3
run git cat-file -p a01ebc3
