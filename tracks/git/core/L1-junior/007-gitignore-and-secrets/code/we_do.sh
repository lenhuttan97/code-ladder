source "$(dirname "$0")/lib.sh"
new_repo site
mkdir -p node_modules/lib logs
touch node_modules/lib/index.js logs/today.txt index.html
printf '%s\n' 'DB_PASSWORD=that' > .env
printf '%s\n' 'DB_PASSWORD=' > .env.example
printf '%s\n' 'node_modules/' 'logs/' '.env*' '!.env.example' > .gitignore
run git status --short
