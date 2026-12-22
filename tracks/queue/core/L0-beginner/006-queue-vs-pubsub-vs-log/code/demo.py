from channels import Log, PubSub, WorkQueue

print("# queue: ba đơn, hai người pha")
orders = WorkQueue()
for order in ["đơn 1", "đơn 2", "đơn 3"]:
    orders.send(order)
print("An nhận", orders.receive())
print("Bình nhận", orders.receive())
print("An nhận", orders.receive())
print("Bình nhận", orders.receive())

print("# pub/sub: một tin, ai đăng ký cũng có bản riêng")
news = PubSub()
news.subscribe("kho")
news.subscribe("kế toán")
news.publish("đơn 1 đã trả tiền")
news.subscribe("báo cáo")
news.publish("đơn 2 đã trả tiền")
for name, inbox in news.inboxes.items():
    print(name, inbox)

print("# log: tin ở lại, mỗi người đọc giữ vị trí của mình")
log = Log()
log.append("đơn 1 đã trả tiền")
print("kho đọc", log.read("kho"))
log.append("đơn 2 đã trả tiền")
print("kho đọc", log.read("kho"))
print("báo cáo đọc", log.read("báo cáo"))
