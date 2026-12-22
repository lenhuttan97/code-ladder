from broker import Broker

MAX_ATTEMPTS = 5


class TemporaryError(Exception):
    pass


class PermanentError(Exception):
    pass


def backoff(attempt, base=1, cap=60):
    return min(cap, base * 2 ** (attempt - 1))


def send_email(address, now):
    if "@" not in address:
        raise PermanentError("địa chỉ sai")
    if now < 5:
        raise TemporaryError("dịch vụ quá tải")


def consume(broker):
    while len(broker) > 0:
        message = broker.receive()
        if message is None:
            broker.wait(1)
            continue
        label = f"giây {broker.now}: {message.body} lần {message.deliveries}"
        try:
            send_email(message.body, broker.now)
        except PermanentError as error:
            print(label, "- bỏ:", error)
            broker.ack(message)
        except TemporaryError as error:
            if message.deliveries == MAX_ATTEMPTS:
                print(label, "- hết lượt")
                broker.ack(message)
            else:
                delay = backoff(message.deliveries)
                print(label, f"- {error}, chờ {delay} giây")
                broker.reject(message, delay=delay)
        else:
            print(label, "- xong")
            broker.ack(message)


if __name__ == "__main__":
    print("Lịch chờ:", [backoff(attempt) for attempt in range(1, 9)])
    broker = Broker()
    broker.send("lan@example.com")
    broker.send("sai-dia-chi")
    consume(broker)
