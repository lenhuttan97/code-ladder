source "$(dirname "$0")/lib.sh"
git init -q --bare -b main github.git
new_repo doi-nhiet-do
put doi.py 'c = 30\nprint(c * 9 / 5 + 32)'
run git add doi.py
run git commit -q -m "Convert 30 C to F"
put doi.py 'c = float(input())\nprint(c * 9 / 5 + 32)'
run git commit -q -am "Read the temperature from the user"
put doi.py 'c = float(input("Độ C: "))\nprint(c * 9 / 5 + 32)'
run git commit -q -am "Ask for the temperature in Vietnamese"
put README.md '# Đổi nhiệt độ\n\nĐổi độ C sang độ F.'
run git add README.md
run git commit -q -m "Add README"
put README.md '# Đổi nhiệt độ\n\nĐổi độ C sang độ F.\n\nChạy: python3 doi.py'
run git commit -q -am "Explain how to run the program"
run git log --oneline
run git remote add origin ../github.git
run git push -q -u origin main
run bash "$here/check_repo.sh" . | sed "s|$here/||"
