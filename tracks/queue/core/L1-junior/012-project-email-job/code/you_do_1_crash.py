from broker import Broker
from email_job import EmailJob

inbox = []
queue, dead_letters = Broker(ack_timeout=30), Broker()
queue.send("lan@example.com", id="dk-1")

message = queue.receive()
inbox.append(message.body)
# the consumer dies here: the email is out, but the id was never stored

queue.wait(30)
EmailJob(queue, dead_letters, inbox.append).run(log=lambda line: None)
print(len(inbox))
