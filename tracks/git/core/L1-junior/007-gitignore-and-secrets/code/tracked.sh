source "$(dirname "$0")/lib.sh"
new_repo app
echo "API_KEY=abc123" > .env
save "Add settings"
echo ".env" > .gitignore
echo "API_KEY=xyz789" > .env
run git status --short
run git rm --cached .env
git add .gitignore
tick
git commit -q -m "Stop tracking .env"
run git status --short
run ls -A
run git log --oneline --format=%s -- .env
run git show HEAD~1:.env
