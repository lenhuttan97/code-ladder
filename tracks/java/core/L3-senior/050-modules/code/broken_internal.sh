source ./build.inc
cp -r src "$out/src"
sed -i 's/import shop.pricing.Discount;/import shop.pricing.internal.Christmas;/; s/ServiceLoader.load(Discount.class)/new Christmas[0]/; s/Discount discount/Christmas discount/' "$out/src/shop.app/shop/app/Main.java"
build "$out/src" | sed "s#$out/##" | grep -A3 'error:'
exit 1
