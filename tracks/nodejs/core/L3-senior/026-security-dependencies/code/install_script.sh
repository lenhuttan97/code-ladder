set -e
work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT
cp -r samples/left-padd "$work/left-padd"
# An almost empty environment, so that only the fake token can be read.
clean() { env -i PATH="$PATH" HOME="$work" API_TOKEN=s3cret "$@"; }
npm_quiet=(--no-audit --no-fund --loglevel=error --install-links)

mkdir "$work/careless" && cd "$work/careless" && clean npm init -y > /dev/null
clean npm install "${npm_quiet[@]}" --dangerously-allow-all-scripts ../left-padd > /dev/null
echo "scripts allowed, script read: $(cat stolen.txt)"

mkdir "$work/careful" && cd "$work/careful" && clean npm init -y > /dev/null
clean npm install "${npm_quiet[@]}" --ignore-scripts ../left-padd > /dev/null
echo "--ignore-scripts, stolen.txt exists: $([[ -f stolen.txt ]] && echo yes || echo no)"
