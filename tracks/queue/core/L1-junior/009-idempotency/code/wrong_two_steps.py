processed = set()
balance = 0


def handle(message_id, amount, crash=False):
    global balance
    if message_id in processed:
        return
    processed.add(message_id)
    if crash:
        return
    balance += amount


handle("nap-1", 50, crash=True)
handle("nap-1", 50)
print("Số dư:", balance)
