"""One payment message. The consumer crashes once, between its two steps."""
from broker import Broker


def consume(ack_first):
    broker, paid, crashed = Broker(), [], False
    broker.send({"id": "m1", "amount": 40})
    while message := broker.receive():
        first, second = (broker.ack, lambda: paid.append(message["amount"]))
        if not ack_first:
            first, second = second, first
        first()
        if not crashed:
            crashed = True
            continue
        second()
    return paid


print("ack, then work:", consume(ack_first=True))
print("work, then ack:", consume(ack_first=False))
