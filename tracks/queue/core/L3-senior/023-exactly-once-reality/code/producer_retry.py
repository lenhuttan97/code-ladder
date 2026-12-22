"""The producer cannot tell 'message lost' from 'answer lost'."""
from broker import Broker


def send_with_retry(broker, message, lost):
    for attempt in range(3):
        if lost != "request" or attempt > 0:
            broker.send(message)
        answer_arrived = attempt > 0
        if answer_arrived:
            return attempt + 1


for lost in ("request", "answer"):
    broker = Broker()
    attempts = send_with_retry(broker, {"id": "m1"}, lost)
    stored = 0
    while broker.receive():
        stored += 1
        broker.ack()
    print(f"{lost} lost: {attempts} attempts, {stored} copies in the queue")
