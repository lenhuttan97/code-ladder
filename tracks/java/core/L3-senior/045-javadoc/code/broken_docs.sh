docs="$(mktemp -d)"
trap 'rm -rf "$docs"' EXIT
javadoc -quiet -Xdoclint:all -Werror -d "$docs" samples/bad/Bad.java 2>&1 | grep -E '(error|warning):'
exit 1
