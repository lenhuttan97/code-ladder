source ./repo.inc
ssh-keygen -q -t ed25519 -N "" -C lan@example.com -f "$work/signing_key"
echo "lan@example.com $(cat "$work/signing_key.pub")" > "$work/allowed_signers"

git config --global gpg.format ssh
git config --global user.signingKey "$work/signing_key.pub"
git config --global gpg.ssh.allowedSignersFile "$work/allowed_signers"

git init -q shop && cd shop
commit app.txt "v1" "Not signed"
echo "v2" >> app.txt && git commit -q -S -am "Signed by Lan"
GIT_AUTHOR_NAME=Boss GIT_COMMITTER_NAME=Boss git commit -q --allow-empty -m "Looks like the boss"

git log --format='%G? | %an | %s'
git verify-commit HEAD~1 2>&1 | cut -d' ' -f1-6
