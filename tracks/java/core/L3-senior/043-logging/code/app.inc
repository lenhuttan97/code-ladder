# Build a copy of the project in a temporary folder, then run one class.
work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT
cp -r app/. "$work"
run_app() { (cd "$work" && mvn -q compile exec:java -Dexec.mainClass="shop.$1"); }
