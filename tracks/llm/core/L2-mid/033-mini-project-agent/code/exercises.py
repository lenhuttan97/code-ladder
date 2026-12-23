"""Solutions for the You Do exercises."""


def write_calls(calls, writes=("renew_loan",)):
    """Tool calls that changed data: a write tool whose result is not an error."""
    return [(name, tool_input) for name, tool_input, _, failed in calls if name in writes and not failed]


def approve_from(allowed_loans):
    """An approval function that only allows renewing the listed loans."""
    return lambda name, tool_input: name == "renew_loan" and tool_input.get("loan_id") in allowed_loans


def average_cost(runs):
    return sum(r["cost"] for r in runs) / len(runs) if runs else 0.0
