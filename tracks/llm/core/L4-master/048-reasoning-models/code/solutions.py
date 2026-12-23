# module: solutions for the exercises
from collections import Counter

from task import END, TO_ID


def majority_vote(answers):
    """The most common final answer of several samples; answers that do not end properly are ignored."""
    finals = [a[a.index(END) - 1] for a in answers if END in a and a.index(END) > 0]
    return Counter(finals).most_common(1)[0][0] if finals else None


def well_formed(answer):
    """True when the answer ends with "= digit ."."""
    digits = {TO_ID[str(d)] for d in range(10)}
    return len(answer) >= 3 and answer[-3] == TO_ID["="] and answer[-2] in digits and answer[-1] == END


def best_strategy(strategies, length_cost):
    """strategies: {name: (accuracy, tokens)}. The name with the highest expected reward."""
    return max(strategies, key=lambda name: strategies[name][0] - length_cost * strategies[name][1])
