source "$(dirname "$0")/lib.sh"
new_repo blog
save "First post" post.txt "Xin chào"
git switch -q -c fix-typo
save "Fix greeting" post.txt "Xin chào!"
git switch -q main
run git log --format=%s main..fix-typo
run git diff --stat main fix-typo
run git branch -m fix-typo fix-greeting
run git branch
