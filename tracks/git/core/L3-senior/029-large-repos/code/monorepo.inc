# A monorepo with three apps and some history.
git init -q mono && cd mono
git config uploadpack.allowFilter true
for app in web mobile api; do
    mkdir -p "apps/$app"
    head -c 300000 /dev/urandom > "apps/$app/assets.bin"
    echo "$app" > "apps/$app/main.txt"
done
echo "read me" > README.md
git add . && git commit -q -m "Start"
for i in 1 2 3; do head -c 300000 /dev/urandom > apps/web/assets.bin; git commit -q -am "New assets $i"; done
cd ..
size() { echo "$(( $(du -sk "$1/.git" | cut -f1) / 100 * 100 )) KB"; }
