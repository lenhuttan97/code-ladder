"""Solutions for the You Do exercises."""
from collections import Counter


def calls_per_tool(trace):
    return dict(Counter(name for _, name, _, _ in trace))


def failed_calls(trace):
    """(tool, input) for every call whose result is an error message."""
    return [(name, tool_input) for _, name, tool_input, result in trace if result.startswith(("KeyError", "TypeError", "LookupError"))]


def over_budget(usage, limit):
    """1-based model call at which the total of input tokens first passes `limit`, or None."""
    total = 0
    for call, tokens in enumerate(usage, 1):
        total += tokens
        if total > limit:
            return call
    return None
