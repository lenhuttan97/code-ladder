from broker import Broker

broker = Broker(ack_timeout=30)
broker.send("chào mừng")
emails = []

message = broker.receive()
emails.append(message.body)
# the consumer dies here, before ack
print("Sau 20 giây:", "chưa giao lại" if broker.wait(20) or broker.receive() is None else "đã giao lại")
broker.wait(10)

message = broker.receive()
emails.append(message.body)
broker.ack(message)
print("Khách nhận", len(emails), "email, còn", len(broker), "tin trong hàng")
