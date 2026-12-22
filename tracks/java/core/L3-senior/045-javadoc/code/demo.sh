docs="$(mktemp -d)"
trap 'rm -rf "$docs"' EXIT
javadoc -quiet -Xdoclint:all -Werror -d "$docs" -sourcepath src shop 2>&1 && echo "no warnings"
(cd "$docs" && ls shop | grep -E '^(Money|package-summary)')
echo "pages mention the exception: $(grep -c 'if <code>parts</code> is less than 1' "$docs/shop/Money.html")"
