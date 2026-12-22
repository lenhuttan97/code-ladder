source "$(dirname "$0")/lib.sh"
unset GIT_ADVICE
git config --file "$work/gitconfig" init.defaultBranch main
export GIT_CONFIG_GLOBAL="$work/gitconfig"
mkdir quan-nuoc && cd quan-nuoc
git init | sed "s|$work|/home/lan|" | sed '1i $ git init'
put menu.txt "trà 30000"
run git status
run git add menu.txt
run git status
run git commit -m "Add tea to the menu"
run git status
