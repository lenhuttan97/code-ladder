from broker import Broker


def run(ack_first):
    broker = Broker(ack_timeout=30)
    for body in ["A", "B", "C"]:
        broker.send(body)

    done = []
    crashed = False
    while len(broker) > 0:
        message = broker.receive()
        if message is None:
            broker.wait(10)
            continue
        if ack_first:
            broker.ack(message)
        if message.body == "B" and not crashed:
            crashed = True
            continue  # the consumer dies here and a new one starts
        done.append(f"{message.body} (lần giao {message.deliveries})")
        if not ack_first:
            broker.ack(message)
    return done


print("Ack trước:", run(ack_first=True))
print("Ack sau:  ", run(ack_first=False))
