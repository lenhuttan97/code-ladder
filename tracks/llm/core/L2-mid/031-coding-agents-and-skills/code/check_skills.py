from repo import SOURCE
from validate_skill import problems

good = (SOURCE / "sample_repo" / "skill" / "SKILL.md").read_text(encoding="utf-8")
print("fix-bug:", problems(good, "fix-bug") or "hợp lệ")
print("Fix_Bug:", problems("---\nname: Fix_Bug\ndescription: \n---\nSửa lỗi.\n", "fix-bug"))
