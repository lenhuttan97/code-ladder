from messages import make_message

inbox = [
    make_message("order.created", {"order_id": 1}, message_id="m-1"),
    make_message("order.cancelled", {"order_id": 1}, message_id="m-2"),
    make_message("order.created", {"order_id": 2}, message_id="m-3"),
]
for message in inbox:
    kind = message["headers"]["type"]
    order_id = message["payload"]["order_id"]
    if kind == "order.created":
        print("pha đơn", order_id)
    elif kind == "order.cancelled":
        print("bỏ đơn", order_id)
