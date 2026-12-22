"""A database transaction does not cover an e-mail or a call to another company."""
sent = []


def handle(processed, message, crash):
    if message["id"] in processed:
        return processed
    sent.append(f"mail for {message['id']}")
    if crash:
        return processed
    return processed | {message["id"]}


processed = handle(set(), {"id": "m1"}, crash=True)
processed = handle(processed, {"id": "m1"}, crash=False)
print(sent)
