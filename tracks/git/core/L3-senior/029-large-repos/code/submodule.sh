source ./repo.inc
git config --global protocol.file.allow always
git init -q ui && ( cd ui && commit button.txt "v1" "Button v1" )
git init -q shop && cd shop
commit app.txt "v1" "Start"
git submodule --quiet add ../ui libs/ui 2> /dev/null
git commit -q -m "Use ui"

( cd ../ui && commit button.txt "v2" "Button v2" )
echo "shop still uses: $(git -C libs/ui log -1 --format=%s)"
git submodule --quiet update --remote libs/ui 2> /dev/null
git commit -q -am "Update ui"
echo "after an explicit update: $(git -C libs/ui log -1 --format=%s)"
git ls-tree HEAD libs/ui | cut -d' ' -f1,2

cd .. && git clone -q "$work/shop" colleague && cd colleague
echo "files in libs/ui after a plain clone: $(ls libs/ui | wc -l)"
git submodule --quiet update --init 2> /dev/null
echo "after submodule update --init: $(ls libs/ui)"
