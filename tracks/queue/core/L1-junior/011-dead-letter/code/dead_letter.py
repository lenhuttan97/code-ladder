import json

from broker import Broker


def total(body):
    order = json.loads(body)
    return order["price"] * order["quantity"]


def consume(main, dead_letters, handle):
    results = []
    while (message := main.receive()) is not None:
        try:
            results.append(handle(message.body))
        except (ValueError, KeyError) as error:
            dead_letters.send({
                "body": message.body,
                "reason": f"{type(error).__name__}: {error}",
                "attempts": message.deliveries,
            })
        main.ack(message)
    return results


def demo_queues():
    main, dead_letters = Broker(), Broker()
    for body in [
        '{"price": 5000, "quantity": 2}',
        "{hỏng",
        '{"quantity": 3}',
        '{"price": 12000, "quantity": 1}',
    ]:
        main.send(body)
    return main, dead_letters


if __name__ == "__main__":
    main, dead_letters = demo_queues()
    print("Kết quả:", consume(main, dead_letters, total))
    print("Hàng chính còn", len(main), "- dead letter có", len(dead_letters))
    while (letter := dead_letters.receive()) is not None:
        print(letter.body["reason"].split(":")[0], "|", letter.body["body"])
