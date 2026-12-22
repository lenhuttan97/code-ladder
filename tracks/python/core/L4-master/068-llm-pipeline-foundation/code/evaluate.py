# module: compare the pipeline with answers written by a person.
from collections import Counter

from pipeline import LABELS, classify


def evaluate(model, examples):
    """`examples` is [(message, right label)]."""
    pairs = Counter((right, classify(model, message).label) for message, right in examples)
    correct = sum(count for (right, got), count in pairs.items() if right == got)
    recall = {}
    for label in LABELS:
        total = sum(count for (right, _), count in pairs.items() if right == label)
        if total:
            recall[label] = pairs[label, label] / total
    return correct / len(examples), recall, pairs
