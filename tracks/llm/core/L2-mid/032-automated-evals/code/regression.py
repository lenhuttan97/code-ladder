"""Rerun the eval whenever the grader prompt changes, and compare case by case."""
from graders import HUMAN, verdicts


def compare(before, after, human=HUMAN):
    """(cases fixed, cases broken) by moving from `before` to `after`."""
    fixed = [i for i, (b, a, h) in enumerate(zip(before, after, human)) if b != h and a == h]
    broken = [i for i, (b, a, h) in enumerate(zip(before, after, human)) if b == h and a != h]
    return fixed, broken


if __name__ == "__main__":
    for old, new in [("vague", "rubric"), ("rubric", "steps")]:
        fixed, broken = compare(verdicts(old), verdicts(new))
        print(f"{old} -> {new}: sửa được {len(fixed)} ca {fixed}, làm hỏng {len(broken)} ca {broken}")
