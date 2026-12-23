import sys

from repo import apply, make_repo, tests_pass
from review import review, working_diff

repo = make_repo()
print("trước khi sửa, test qua:", tests_pass(repo))
apply(repo, sys.argv[1] if len(sys.argv) > 1 else "good.patch")
print("sau khi sửa, test qua:  ", tests_pass(repo))
findings = review(working_diff(repo))
print("soát diff:", findings or "không có cảnh báo")
