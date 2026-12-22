CRITERIA = [
    "one question, said in one sentence",
    "the learner predicts before running",
    "the demo runs and prints numbers",
    "every new word is explained when it first appears",
    "one wrong idea is shown and corrected",
    "the learner answers a question at the end",
]


def missing(answers):
    """`answers` holds one True/False per criterion."""
    if len(answers) != len(CRITERIA):
        raise ValueError(f"expected {len(CRITERIA)} answers, got {len(answers)}")
    return [name for name, ok in zip(CRITERIA, answers) if not ok]


if __name__ == "__main__":
    print(missing([True, False, True, True, False, True]))
