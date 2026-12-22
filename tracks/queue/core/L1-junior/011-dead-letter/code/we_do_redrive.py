import json

from dead_letter import consume, demo_queues, total


def redrive(dead_letters, main, reason):
    kept = []
    while (letter := dead_letters.receive()) is not None:
        if letter.body["reason"].startswith(reason):
            main.send(letter.body["body"])
            dead_letters.ack(letter)
        else:
            kept.append(letter)
    for letter in kept:
        dead_letters.reject(letter)


def total_with_gifts(body):
    order = json.loads(body)
    return order.get("price", 0) * order["quantity"]


if __name__ == "__main__":
    main, dead_letters = demo_queues()
    consume(main, dead_letters, total)
    redrive(dead_letters, main, "KeyError")
    print("Hàng chính:", len(main), "- dead letter:", len(dead_letters))
    print("Kết quả:", consume(main, dead_letters, total_with_gifts))
    print("Dead letter còn:", len(dead_letters))
