source "$(dirname "$0")/lib.sh"
new_repo app
mkdir build
echo "print('hi')" > app.py
echo "API_KEY=abc123" > .env
echo "output" > build/app.bin
run git status --short
printf '%s\n' '.env' 'build/' '*.log' > .gitignore
echo "error" > debug.log
run git status --short
run git check-ignore -v debug.log
save "Add app"
run git ls-files
