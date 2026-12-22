source "$(dirname "$0")/lib.sh"
new_repo shop
printf '%s\n' "def tax(price):" "    return price // 10" > tax.py
printf '%s\n' "from tax import tax" "print(tax(50000))" > app.py
save "Add tax"
git switch -q -c rename
printf '%s\n' "def vat(price):" "    return price // 10" > tax.py
printf '%s\n' "from tax import vat" "print(vat(50000))" > app.py
save "Rename tax to vat"
git switch -q main
printf '%s\n' "from tax import tax" "print(tax(80000))" > report.py
save "Add report"
run git merge -q --no-edit rename
run git status --short
echo '$ python3 report.py'
PYTHONDONTWRITEBYTECODE=1 python3 report.py 2>&1 | tail -1 | sed "s|(.*/|(|" || true
