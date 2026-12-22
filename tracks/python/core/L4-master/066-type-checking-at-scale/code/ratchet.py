"""Fail when a commit adds type errors to a module, and say when the baseline can shrink."""
import re
import sys
from collections import Counter

LINE = re.compile(r"^(?P<file>[^:]+):\d+: error: ")


def count_errors(mypy_output):
    return Counter(match["file"] for line in mypy_output.splitlines() if (match := LINE.match(line)))


def compare(baseline, current):
    """Return (problems, improvements) as lists of messages."""
    problems, improvements = [], []
    for file in sorted(baseline.keys() | current.keys()):
        before, now = baseline.get(file, 0), current.get(file, 0)
        if now > before:
            problems.append(f"{file}: {before} -> {now}")
        elif now < before:
            improvements.append(f"{file}: {before} -> {now}")
    return problems, improvements


if __name__ == "__main__":
    old = "shop/a.py:1: error: x\nshop/a.py:9: error: y\nshop/b.py:3: error: z"
    new = "shop/a.py:1: error: x\nshop/c.py:2: error: w\nshop/c.py:2: note: help"
    problems, improvements = compare(count_errors(old), count_errors(new))
    print("worse: ", problems)
    print("better:", improvements)
    sys.exit(0)
