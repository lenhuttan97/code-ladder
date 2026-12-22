"""Solutions for the exercises."""
from account import apply, balance_of


def project_monthly(events):
    """Exercise 1: a second view of the same events."""
    totals = {}
    for event in events:
        if event["type"] == "Deposited":
            month = event["on"][:7]
            totals[month] = totals.get(month, 0) + event["amount"]
    return totals


def balance_with_snapshot(snapshot, events):
    """Exercise 2: snapshot = (number of events already counted, balance)."""
    counted, balance = snapshot
    return balance_of(events[counted:], balance)


def append(stream, event, expected_length):
    """Exercise 3: refuse the write when somebody else wrote in between."""
    if len(stream) != expected_length:
        raise RuntimeError(f"stream moved from {expected_length} to {len(stream)}, read again")
    stream.append(event)
