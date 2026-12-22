from broker import Broker

MAX_ATTEMPTS = 3
main, dead_letters = Broker(), Broker()
main.send("gọi dịch vụ hỏng")
while (message := main.receive()) is not None:
    if message.deliveries < MAX_ATTEMPTS:
        main.reject(message)
    else:
        dead_letters.send({"body": message.body, "attempts": message.deliveries})
        main.ack(message)
print(len(dead_letters), dead_letters.receive().body["attempts"])
