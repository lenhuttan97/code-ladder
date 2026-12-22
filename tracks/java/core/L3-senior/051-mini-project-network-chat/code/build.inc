# Compile everything into a temporary folder.
classes="$(mktemp -d)"
trap 'rm -rf "$classes"' EXIT
javac -Xlint:all,-this-escape -Werror -d "$classes" src/chat/*.java
