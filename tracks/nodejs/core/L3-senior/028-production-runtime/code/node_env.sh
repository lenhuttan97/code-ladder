echo "default: $(node -p 'process.env.NODE_ENV')"
work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT
mkdir "$work/lib" "$work/tool" "$work/app"
echo '{ "name": "lib", "version": "1.0.0" }' > "$work/lib/package.json"
echo '{ "name": "tool", "version": "1.0.0" }' > "$work/tool/package.json"
cd "$work/app"
echo '{ "name": "app", "dependencies": { "lib": "file:../lib" }, "devDependencies": { "tool": "file:../tool" } }' > package.json
npm install --no-audit --no-fund > /dev/null
echo "development: $(ls node_modules | xargs)"
npm ci --omit=dev --no-audit --no-fund > /dev/null
echo "production:  $(ls node_modules | xargs)"
