# Compile both modules into a temporary folder.
out="$(mktemp -d)"
trap 'rm -rf "$out"' EXIT
build() { javac -d "$out/mods" --module-source-path "$1" $(find "$1" -name '*.java' | sort) 2>&1; }
