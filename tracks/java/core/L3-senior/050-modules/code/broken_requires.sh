source ./build.inc
cp -r src "$out/src"
sed -i '/requires/d; /uses/d' "$out/src/shop.app/module-info.java"
build "$out/src" | sed "s#$out/##" | grep -m1 -A3 'error:'
exit 1
