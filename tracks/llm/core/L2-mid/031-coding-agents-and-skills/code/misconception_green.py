from repo import apply, make_repo, tests_pass

repo = make_repo()
apply(repo, "cheating.patch")
if tests_pass(repo):
    print("Test xanh, nhận thay đổi.")
namespace = {}
exec((repo / "pricing.py").read_text(), namespace)
print("10 món giá 10.000 đồng, khách trả:", namespace["line_total"](10_000, 10))
