# module: run inside a rescued repository: bash verify.sh
status=0
expect() {
    if eval "$2"; then echo "ok   $1"; else echo "MISS $1"; status=1; fi
}
expect "main has no loyalty points" '! git cat-file -e main:points.txt 2> /dev/null'
expect "branch loyalty has both commits" '[[ "$(git log --format=%s main..loyalty 2> /dev/null | grep -c "loyalty points")" == 2 ]]'
expect "branch coupon is back" 'git cat-file -e coupon:coupon.txt 2> /dev/null'
expect "total works on main" '[[ "$(git show main:total.sh | bash -s 100 3)" == 300 ]]'
expect "history was not rewritten" 'git merge-base --is-ancestor v1.0.0 main && git log --format=%s main | grep -q "^Clean up total$"'
expect "contact is committed" 'git cat-file -e main:contact.txt 2> /dev/null'
exit $status
