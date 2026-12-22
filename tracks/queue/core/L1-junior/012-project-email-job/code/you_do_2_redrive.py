from broker import Broker
from email_job import EmailJob, PermanentError

inbox = []


def send_email(address):
    if "@" not in address:
        raise PermanentError("địa chỉ sai")
    inbox.append(address)


queue, dead_letters = Broker(), Broker()
queue.send("hoa-example.com", id="dk-9")
job = EmailJob(queue, dead_letters, send_email)
job.handle_next()

letter = dead_letters.receive()
queue.send("hoa@example.com", id=letter.body["id"])
dead_letters.ack(letter)
print(job.handle_next())
print(inbox)
