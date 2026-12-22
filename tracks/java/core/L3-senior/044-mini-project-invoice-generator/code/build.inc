# Compile everything into a temporary folder.
classes="$(mktemp -d)"
trap 'rm -rf "$classes"' EXIT
javac -Xlint:all -Werror -d "$classes" src/invoice/*.java
