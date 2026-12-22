source ./repo.inc
source "$here/monorepo.inc"
git clone -q --filter=blob:none --sparse "file://$work/mono" work && cd work
git sparse-checkout set apps/mobile
ls apps
missing="$(git rev-list --objects --all --missing=print | grep -c '^?')"
echo "file versions not downloaded yet: $missing"
