# Type-check without writing any .js file.
npx --yes -p typescript@7.1.2 tsc --project "${1:-tsconfig.json}" && echo "no type errors"
