source "$(dirname "$0")/lib.sh"
new_repo notes
mkdir -p drafts photos
touch a.tmp drafts/b.tmp drafts/keep.md photos/x.jpg photos/logo.png
printf '%s\n' '*.tmp' 'photos/*' '!photos/logo.png' > .gitignore
run git status --short -uall
