source "$(dirname "$0")/lib.sh"
new_repo shop
for message in "feat: add cart" "Fixed bug" "docs: explain setup" "fix(cart): keep items after reload" "update" "feat!: drop old price format"; do
    tick
    git commit -q --allow-empty -m "$message"
done
run git log --reverse --format=%s --extended-regexp --grep '^(feat|fix|docs|test|chore|refactor)(\([a-z-]+\))?!?: '
