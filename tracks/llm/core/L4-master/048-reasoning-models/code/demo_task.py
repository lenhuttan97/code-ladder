from task import WORDS, direct, question, stepwise

for digits in ((3, 5), (3, 5, 9, 2)):
    for answer in (direct(digits), stepwise(digits)):
        print(" ".join(WORDS[i] for i in question(digits)), "|", " ".join(WORDS[i] for i in answer))
