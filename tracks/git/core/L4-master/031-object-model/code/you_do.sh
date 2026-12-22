source ./lib.sh
new_repo shop

echo "1. two files, same content:"
printf 'tea\n' > a.txt
printf 'tea\n' > b.txt
git add .
git cat-file --batch-all-objects --batch-check

echo "2. a commit with a parent, made by hand:"
save "first"
printf 'milk\n' > c.txt
git add c.txt
tick
child=$(git commit-tree "$(git write-tree)" -p HEAD -m "second")
git update-ref refs/heads/main "$child"
git log --format='%h %s'
