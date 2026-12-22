# Shared setup: a throwaway repository with fixed author and dates, so commit ids never change.
set -euo pipefail
export GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_NOSYSTEM=1 GIT_PAGER=cat GIT_EDITOR=true LC_ALL=C
export GIT_AUTHOR_NAME=Lan GIT_AUTHOR_EMAIL=lan@example.com GIT_COMMITTER_NAME=Lan GIT_COMMITTER_EMAIL=lan@example.com
export GIT_ADVICE=0
clock=1772350000

here="$(cd "$(dirname "$0")" && pwd)"
work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT
cd "$work"

tick() {
    clock=$((clock + 60))
    export GIT_AUTHOR_DATE="$clock +0700" GIT_COMMITTER_DATE="$clock +0700"
}

# new_repo <folder>: create it and step inside
new_repo() {
    git init -q -b main "$1"
    cd "$1"
}

# save <message> [file content]: write the file (if given) and commit everything
save() {
    if [[ $# -eq 3 ]]; then printf '%b\n' "$3" > "$2"; fi
    tick
    git add -A
    git commit -q -m "$1"
}

# run <command...>: print the command like a terminal, then its output; failures are shown, not fatal
run() {
    local shown="" arg
    for arg in "$@"; do
        [[ "$arg" =~ [[:space:]\*] ]] && arg="'$arg'"
        shown+=" $arg"
    done
    echo "\$$shown"
    tick
    "$@" 2>&1 || true
}

# put <file> <content>: write a file and say so in the output
put() {
    printf '%b\n' "$2" > "$1"
    echo "# ghi $1: $(printf '%b' "$2" | paste -sd'|' | sed 's/|/ | /g')"
}
