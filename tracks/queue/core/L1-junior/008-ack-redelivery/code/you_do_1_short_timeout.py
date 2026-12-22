from broker import Broker

broker = Broker(ack_timeout=5)
broker.send("xuất báo cáo")
first = broker.receive()
broker.wait(8)
second = broker.receive()
print(second.deliveries)
