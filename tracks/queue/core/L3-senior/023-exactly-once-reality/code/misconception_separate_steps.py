"""Saving the id outside the transaction moves the gap, it does not close it."""
seen, balance = set(), 0


def handle(message, crash):
    global balance
    if message["id"] in seen:
        return
    seen.add(message["id"])
    if crash:
        return
    balance += message["amount"]


handle({"id": "m1", "amount": 40}, crash=True)
handle({"id": "m1", "amount": 40}, crash=False)
print("balance:", balance, "expected 40")
