import sys

from cases import CASES
from graders import verdicts

name = sys.argv[1] if len(sys.argv) > 1 else "rubric"
shown = 0
for i, (grade, (question, reference, answer, label)) in enumerate(zip(verdicts(name), CASES)):
    if grade != label and shown < 4:
        shown += 1
        print(f"ca {i}: người {label}, {name} {grade}")
        print(f"    đáp án: {reference}")
        print(f"    bài:    {answer}")
