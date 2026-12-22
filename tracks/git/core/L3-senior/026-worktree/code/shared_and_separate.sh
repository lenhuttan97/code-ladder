source ./repo.inc
git init -q shop && cd shop
echo ".env" > .gitignore
commit app.txt "v1" "Start"
git add .gitignore && git commit -q -m "Ignore .env"
echo "PORT=8000" > .env
echo "wip" >> app.txt && git stash push -q -m "from the main folder"
git worktree add -q -b feature ../shop-feature

cd ../shop-feature
echo "ignored files are not copied: $(ls -A | grep -c '^.env$' || true)"
echo "stash is shared: $(git stash list)"
