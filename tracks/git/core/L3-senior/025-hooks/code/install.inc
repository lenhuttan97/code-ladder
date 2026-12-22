# Copy the hooks into the repository and tell Git where they are.
mkdir -p .githooks
cp "$here/pre-commit" "$here/commit-msg" .githooks/
git config core.hooksPath .githooks
