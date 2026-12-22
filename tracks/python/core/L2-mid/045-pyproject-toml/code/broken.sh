try() {
    dir="$(mktemp -d)"
    cp -r project/. "$dir"
    sed -i "$2" "$dir/pyproject.toml"
    echo "== $1"
    (cd "$dir" && uv sync 2>&1 || true) | tr -s " \n│" " " | grep -oE "$3" | head -1
    rm -rf "$dir"
}
export UV_NO_PROGRESS=1
try "missing quote" 's/^name = .*/name = wordcount/' 'TOML parse error at line [0-9]+, column [0-9]+'
try "requires a newer Python" 's/^requires-python = .*/requires-python = ">=4.0"/' "No interpreter found for Python >=4.0"
try "dependency that does not exist" 's/^dependencies = .*/dependencies = ["idna==0.0.99"]/' 'no version of idna==0.0.99'
