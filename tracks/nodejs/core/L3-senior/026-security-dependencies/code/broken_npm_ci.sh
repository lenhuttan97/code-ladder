work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT
mkdir "$work/a" "$work/app" && cd "$work"
echo '{ "name": "a", "version": "1.0.0" }' > a/package.json
cd app
echo '{ "name": "app", "version": "1.0.0", "dependencies": {} }' > package.json
npm install --no-audit --no-fund > /dev/null
echo '{ "name": "app", "version": "1.0.0", "dependencies": { "a": "file:../a" } }' > package.json
npm ci --no-audit --no-fund 2>&1 | grep -E 'can only install|Missing'
exit 1
