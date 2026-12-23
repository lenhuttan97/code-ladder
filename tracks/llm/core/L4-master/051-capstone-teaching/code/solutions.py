# module: solutions for the exercises
from agent import TOOLS


def run_safely(decision, allowed=frozenset({"check_stock"})):
    """Run a tool call from a model, refusing anything not on the list."""
    name = decision.get("tool")
    if name not in allowed or name not in TOOLS:
        return f"error: unknown tool {name!r}"
    return TOOLS[name](decision["item"])


def tools_used(history):
    """The items looked up, in order. Useful for asking a learner to predict them."""
    return [entry["item"] for entry in history if entry["role"] == "tool"]


def score_answers(expected, given):
    """Share of prediction questions a learner got right, and the ones to teach again."""
    missed = [question for question, answer in expected.items() if given.get(question) != answer]
    return 1 - len(missed) / len(expected), missed
