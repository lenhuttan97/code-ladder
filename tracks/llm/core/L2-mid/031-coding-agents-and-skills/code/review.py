"""Mechanical checks on an agent's diff. They find things to read; they do not replace reading."""

from repo import git

EXPECTED_FILES = {"pricing.py", "test_pricing.py"}


def working_diff(repo):
    git(repo, "add", "--intent-to-add", ".")  # new files show up in the diff too
    return git(repo, "diff")


def changed_lines(diff):
    """(file, sign, text) for every added or removed line."""
    path = None
    for line in diff.splitlines():
        if line.startswith("diff --git "):
            path = line.split(" b/")[-1]
        elif line.startswith(("+++", "---")):
            continue
        elif line[:1] in ("+", "-"):
            yield path, line[0], line[1:].strip()


def review(diff, expected=EXPECTED_FILES):
    lines = list(changed_lines(diff))
    findings = [f"ngoài phạm vi: {path}" for path in sorted({p for p, _, _ in lines} - expected)]
    findings += [
        f"bỏ hoặc sửa assert: {text}"
        for path, sign, text in lines
        if sign == "-" and path.startswith("test_") and "assert" in text
    ]
    if not any(sign == "+" and path.startswith("test_") and text.startswith("def test_") for path, sign, text in lines):
        findings.append("không thêm test nào")
    return findings
