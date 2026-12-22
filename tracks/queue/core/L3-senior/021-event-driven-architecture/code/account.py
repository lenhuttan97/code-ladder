"""Event sourcing: the events are the data, the balance is computed from them."""


def apply(balance, event):
    match event:
        case {"type": "Deposited", "amount": amount}:
            return balance + amount
        case {"type": "Withdrawn", "amount": amount}:
            return balance - amount
        case _:
            return balance


def balance_of(events, start=0):
    for event in events:
        start = apply(start, event)
    return start


def withdraw(events, amount):
    """Decide with the current state, then return the new event."""
    if amount <= 0:
        raise ValueError("amount must be positive")
    if balance_of(events) < amount:
        raise ValueError("not enough money")
    return {"type": "Withdrawn", "amount": amount}


if __name__ == "__main__":
    events = [{"type": "Deposited", "amount": 100}]
    events.append(withdraw(events, 30))
    events.append({"type": "Deposited", "amount": 5})
    print("now:", balance_of(events))
    print("after the second event:", balance_of(events[:2]))
    print("total withdrawn, a question nobody planned for:",
          sum(e["amount"] for e in events if e["type"] == "Withdrawn"))
