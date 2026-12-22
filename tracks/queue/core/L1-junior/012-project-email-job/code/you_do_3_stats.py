from broker import Broker
from email_job import EmailJob, PermanentError


def send_email(address):
    if "@" not in address:
        raise PermanentError("địa chỉ sai")


counts = {}


def count(line):
    result = line.split(": ", 1)[1]
    counts[result] = counts.get(result, 0) + 1


queue, dead_letters = Broker(), Broker()
for address in ["a@example.com", "sai", "b@example.com"]:
    queue.send(address)
EmailJob(queue, dead_letters, send_email).run(log=count)
print(counts)
