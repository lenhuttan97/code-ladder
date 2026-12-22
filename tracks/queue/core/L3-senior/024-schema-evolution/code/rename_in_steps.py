"""Rename total -> amount without stopping anybody: expand, migrate, contract."""


def old_consumer(message):
    return message["total"]


def new_consumer(message):
    return message["amount"] if "amount" in message else message["total"]


PRODUCERS = {
    "1. start": lambda value: {"total": value},
    "2. expand: send both": lambda value: {"total": value, "amount": value},
    "3. contract: only new": lambda value: {"amount": value},
}


def works(consumer, message):
    try:
        return consumer(message) == 20
    except KeyError:
        return False


for name, producer in PRODUCERS.items():
    message = producer(20)
    print(f"{name:<24} old consumer: {works(old_consumer, message)}, new consumer: {works(new_consumer, message)}")
