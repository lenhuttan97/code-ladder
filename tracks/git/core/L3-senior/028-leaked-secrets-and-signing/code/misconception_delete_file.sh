source ./repo.inc
git init -q shop && cd shop
commit app.txt "v1" "Start"
commit .env "API_KEY=s3cret-123" "Add settings"
git rm -q .env && git commit -q -m "Remove .env"

echo "files now: $(ls -A | grep -v '^.git$')"
echo "still in history: $(git log --all -p --format= -S's3cret-123' -- .env | grep '^+API_KEY')"
