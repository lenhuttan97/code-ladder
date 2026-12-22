source ./build.inc
build src
jlink --module-path "$out/mods" --add-modules shop.app,shop.pricing --launcher shop=shop.app/shop.app.Main \
    --strip-debug --no-header-files --no-man-pages --output "$out/image"
"$out/image/bin/shop"
"$out/image/bin/java" --list-modules | sed 's/@.*//'
full="$(du -sm "$(dirname "$(dirname "$(readlink -f "$(command -v java)")")")" | cut -f1)"
small="$(du -sm "$out/image" | cut -f1)"
echo "image is less than half of the full JDK: $(( small * 2 < full ))"
