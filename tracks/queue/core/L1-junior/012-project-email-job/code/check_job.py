from broker import Broker
from email_job import EmailJob, PermanentError, TemporaryError

inbox = []


def flaky_email(address):
    if "@" not in address:
        raise PermanentError("địa chỉ sai")
    if queue.now < 2:
        raise TemporaryError("quá tải")
    inbox.append(address)


queue, dead_letters = Broker(), Broker()
queue.send("lan@example.com", id="dk-1")
queue.send("sai-dia-chi", id="dk-2")
queue.send("lan@example.com", id="dk-1", delay=5)
EmailJob(queue, dead_letters, flaky_email).run()

print("Hộp thư:", inbox)
print("Dead letter:", dead_letters.receive().body)
assert inbox.count("lan@example.com") == 1
