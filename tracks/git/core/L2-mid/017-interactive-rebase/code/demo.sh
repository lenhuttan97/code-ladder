source "$(dirname "$0")/lib.sh"
new_repo shop
save "Add menu" menu.txt "trà"
git switch -q -c feature
save "Add cart" cart.txt "giỏ"
save "wip" cart.txt "giỏ\nxóa món"
save "Add coupon" coupon.txt "giảm 10%"
save "fix typo in cart" cart.txt "giỏ hàng\nxóa món"

run git log --oneline main..feature

cat > "$work/plan.sh" <<'PLAN'
echo "--- the list Git opens (oldest first):"
grep -v '^#' "$1" | grep .
lines=()
mapfile -t lines < <(grep '^pick' "$1")
{
    echo "${lines[0]}"
    echo "${lines[1]/pick/fixup}"
    echo "${lines[3]/pick/fixup}"
    echo "${lines[2]}"
} > "$1"
echo "--- after editing:"
cat "$1"
echo "---"
PLAN
GIT_SEQUENCE_EDITOR="bash $work/plan.sh" run git rebase -q -i main
run git log --oneline main..feature
run cat cart.txt
