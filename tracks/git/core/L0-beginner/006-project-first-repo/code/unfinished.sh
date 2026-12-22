source "$(dirname "$0")/lib.sh"
new_repo bai-tap
save "update" doi.py "print(86)"
save "update" doi.py "print(86.0)"
put README.md "# Bài tập"
run bash "$here/check_repo.sh" . | sed "s|$here/||"
