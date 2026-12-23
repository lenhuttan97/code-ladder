"""Verdicts from a recorded LLM grader or from code, and how far they agree with a person."""
import json
import re
from pathlib import Path

from cases import CASES

HUMAN = [label for _, _, _, label in CASES]


def load_replies():
    path = Path(__file__).with_name("grader_run.json")
    return json.loads(path.read_text(encoding="utf-8"))


def verdict(reply):
    """"pass", "fail" or None when the reply holds no readable verdict.

    A "VERDICT:" line wins; otherwise the first word must be the verdict.
    """
    marked = re.findall(r"VERDICT:\W*(pass|fail)\b", reply, re.IGNORECASE)
    if marked:
        return marked[-1].lower()
    first = re.match(r"\W*(pass|fail)\b", reply, re.IGNORECASE)
    return first[1].lower() if first else None


def code_grader(reference, answer):
    """pass when every number written in the reference also appears in the answer."""
    numbers = re.findall(r"\d+(?:\.\d+)*", reference)
    return "pass" if all(n in answer for n in numbers) else "fail"


def verdicts(name):
    if name == "code":
        return [code_grader(reference, answer) for _, reference, answer, _ in CASES]
    return [verdict(reply) for reply in load_replies()["replies"][name]]


def agreement(grader, human=HUMAN):
    return sum(g == h for g, h in zip(grader, human, strict=True)) / len(human)


def kappa(grader, human=HUMAN):
    """Cohen's kappa: agreement beyond what two raters with these label shares reach by chance."""
    observed = agreement(grader, human)
    chance = sum(grader.count(label) * human.count(label) for label in ("pass", "fail")) / len(human) ** 2
    return (observed - chance) / (1 - chance) if chance < 1 else 0.0


def confusion(grader, human=HUMAN):
    pairs = list(zip(grader, human, strict=True))
    return {
        "false_pass": sum(g == "pass" and h == "fail" for g, h in pairs),
        "false_fail": sum(g == "fail" and h == "pass" for g, h in pairs),
        "unreadable": sum(g is None for g, _ in pairs),
    }
