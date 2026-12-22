from broker import Broker

broker = Broker(ack_timeout=30)
broker.send("gửi hóa đơn")
sent = 0
for _ in range(3):
    if broker.receive() is not None:
        sent += 1
    broker.wait(30)
print("Đã gửi", sent, "hóa đơn, còn", len(broker), "tin")
