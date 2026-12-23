"""Solutions for the You Do exercises."""
from collections import Counter


def majority(*verdict_lists):
    """Case by case, the label most graders give; None on a tie or when nothing is readable."""
    result = []
    for votes in zip(*verdict_lists, strict=True):
        counts = Counter(v for v in votes if v).most_common(2)
        tie = len(counts) > 1 and counts[0][1] == counts[1][1]
        result.append(None if tie or not counts else counts[0][0])
    return result


def needs_human(first, second):
    """Cases where two graders disagree or either is unreadable: send these to a person."""
    return [i for i, (a, b) in enumerate(zip(first, second, strict=True)) if a is None or a != b]


def gate(score_before, score_after, broken_cases):
    """Accept a prompt change only if it does not score lower and breaks nothing."""
    return score_after >= score_before and not broken_cases
