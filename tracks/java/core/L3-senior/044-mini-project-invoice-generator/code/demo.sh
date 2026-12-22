source ./build.inc
java -cp "$classes" invoice.Main 2>&1 | sed -E "s/^[A-Z][a-z]{2} [0-9]+, .* (invoice\.)/<time> \1/"
