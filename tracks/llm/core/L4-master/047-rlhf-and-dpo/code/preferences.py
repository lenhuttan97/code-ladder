# module: preference data, written by rules instead of people
from world import ANSWERS, TRAIN_TOPICS


def politeness():
    """Same content, the polite style wins."""
    return [(t, ("dạ", ANSWERS[t], "."), ("hả", ANSWERS[t], ".")) for t in TRAIN_TOPICS]


def flattery():
    """A careless rater: a polite wrong answer beats a curt correct one."""
    wrong = {t: ANSWERS[TRAIN_TOPICS[(i + 1) % len(TRAIN_TOPICS)]] for i, t in enumerate(TRAIN_TOPICS)}
    return [(t, ("dạ", wrong[t], "."), ("hả", ANSWERS[t], ".")) for t in TRAIN_TOPICS]


def quality():
    """Both answers are polite, the correct one wins."""
    return [(t, ("dạ", ANSWERS[t], "."), wrong) for t, wrong, _ in flattery()]
