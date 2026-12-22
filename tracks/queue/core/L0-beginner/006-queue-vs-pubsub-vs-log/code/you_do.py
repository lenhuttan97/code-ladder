from channels import PubSub, WorkQueue

queue = WorkQueue()
queue.send("ảnh 1")
queue.send("ảnh 2")
print([queue.receive(), queue.receive(), queue.receive()])

pubsub = PubSub()
pubsub.publish("giảm giá")
pubsub.subscribe("An")
pubsub.publish("mở cửa muộn")
print(pubsub.inboxes)
