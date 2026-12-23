from repo import apply, make_repo, tests_pass
from review import review, working_diff

repo = make_repo()
apply(repo, "cheating.patch")
print("test qua:", tests_pass(repo))
for finding in review(working_diff(repo)):
    print(" -", finding)
