source "$(dirname "$0")/lib.sh"
export GIT_CONFIG_GLOBAL="$work/gitconfig"
run git config --global user.name "Lan Nguyen"
run git config --global user.email lan@example.com
run git config --global init.defaultBranch main
run git config --global --list
