source "$(dirname "$0")/lib.sh"
new_repo app
save "Add app" app.sh "echo ok"
save "Add page" page.txt "1"
save "Break build" app.sh "echo ok("
save "Style" page.txt "2"
save "Fix build, wrong text" app.sh "echo oke"
save "More style" page.txt "3"

cat > "$work/check.sh" <<'CHECK'
bash -n app.sh 2> /dev/null || exit 125
[[ "$(bash app.sh)" == ok ]]
CHECK
run git bisect start HEAD HEAD~4
git bisect run bash "$work/check.sh" > "$work/log" 2>&1 || true
grep -E "only 'skip'|first bad|^[0-9a-f]{40}" "$work/log" | cut -c1-60
git bisect reset > /dev/null 2>&1
