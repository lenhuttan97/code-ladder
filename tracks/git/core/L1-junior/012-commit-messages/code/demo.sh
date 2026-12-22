source "$(dirname "$0")/lib.sh"
new_repo shop
save "chore: add project skeleton" price.py "def total(price, qty):\n    return price * qty"
printf '%b\n' "def total(price, qty):\n    if qty < 0:\n        raise ValueError('qty must be positive')\n    return price * qty" > price.py
echo "# Shop" > README.md
run git status --short
run git add price.py
run git commit -q -m "fix(price): reject negative quantity" -m "A typo in the form sent -1 and produced a refund."
run git add README.md
run git commit -q -m "docs: add readme"
run git log --format=%s
run git log -1 --format=%B HEAD~1
