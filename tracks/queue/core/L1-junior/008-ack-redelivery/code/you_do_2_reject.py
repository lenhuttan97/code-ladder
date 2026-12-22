from broker import Broker

broker = Broker()
broker.send("hỏng")
broker.send("tốt")
bad_deliveries = 0
for _ in range(6):
    message = broker.receive()
    if message.body == "hỏng":
        bad_deliveries += 1
        broker.reject(message)
    else:
        broker.ack(message)
print(bad_deliveries)
