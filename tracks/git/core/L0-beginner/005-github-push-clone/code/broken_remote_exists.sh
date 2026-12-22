source "$(dirname "$0")/lib.sh"
new_repo quan-nuoc
run git remote add origin git@github.com:lan/quan-nuoc.git
run git remote add origin git@github.com:lan/quan-nuoc-moi.git
run git remote set-url origin git@github.com:lan/quan-nuoc-moi.git
run git remote -v
