#!/usr/bin/env bash
# module: create the broken repository in a folder you can keep: bash practice.sh ~/rescue
set -euo pipefail
target="${1:?usage: bash practice.sh <new folder>}"
[[ -e "$target" ]] && { echo "$target already exists" >&2; exit 1; }
target="$(realpath -m "$target")"
source "$(dirname "$0")/lib.sh"
source "$here/broken_repo.sh"
build_broken_repo
mkdir -p "$(dirname "$target")"
cp -r "$work/shop" "$target"
echo "Broken repository ready in $target"
