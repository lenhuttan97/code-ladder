# Sourced by every example: a throwaway folder, fixed dates, and no personal Git settings.
set -euo pipefail
here="$PWD"
work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT
export HOME="$work" GIT_CONFIG_NOSYSTEM=1 LC_ALL=C
export GIT_AUTHOR_NAME=Lan GIT_AUTHOR_EMAIL=lan@example.com GIT_AUTHOR_DATE="2026-12-01T09:00:00Z"
export GIT_COMMITTER_NAME=Lan GIT_COMMITTER_EMAIL=lan@example.com GIT_COMMITTER_DATE="2026-12-01T09:00:00Z"
git config --global init.defaultBranch main
git config --global advice.detachedHead false
cd "$work"

commit() {  # commit <file> <text> <message>
    mkdir -p "$(dirname "$1")"
    echo "$2" >> "$1"
    git add "$1"
    git commit -q -m "$3"
}
