from channels import PubSub

emails = PubSub()
emails.subscribe("worker 1")
emails.subscribe("worker 2")
emails.publish("gửi thư cho An")
for worker, inbox in emails.inboxes.items():
    print(worker, "làm:", inbox[0])
