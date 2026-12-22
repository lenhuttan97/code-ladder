source ./build.inc
build src
java --module-path "$out/mods" --module shop.app/shop.app.Main
java --module-path "$out/mods" --describe-module shop.pricing | sed 's/ file:.*//' | sort
