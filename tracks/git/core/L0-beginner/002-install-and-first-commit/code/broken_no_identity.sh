source "$(dirname "$0")/lib.sh"
unset GIT_AUTHOR_NAME GIT_AUTHOR_EMAIL GIT_COMMITTER_NAME GIT_COMMITTER_EMAIL EMAIL
new_repo quan-nuoc
git config user.useConfigOnly true
put menu.txt "trà 30000"
run git add menu.txt
run git commit -m "Add tea to the menu"
