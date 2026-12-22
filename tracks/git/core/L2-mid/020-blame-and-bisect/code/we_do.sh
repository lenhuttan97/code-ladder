source "$(dirname "$0")/lib.sh"
new_repo app
save "Add config" config.txt "timeout=30\nretries=3"
save "Tune network" config.txt "timeout=5\nretries=3"
save "Drop retries" config.txt "timeout=5"

run git log --oneline -S'retries' -- config.txt
run git show --format=%s HEAD
