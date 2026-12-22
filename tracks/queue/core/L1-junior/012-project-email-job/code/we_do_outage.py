from broker import Broker
from email_job import EmailJob, TemporaryError

calls = 0


def broken_email(address):
    global calls
    calls += 1
    raise TemporaryError("mất kết nối")


queue, dead_letters = Broker(), Broker()
queue.send("minh@example.com")
job = EmailJob(queue, dead_letters, broken_email)
job.run(log=lambda line: None)
print("Số lần gọi:", calls)
print("Hàng chính:", len(queue), "- lý do:", dead_letters.receive().body["reason"])
