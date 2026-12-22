from messages import make_message

message = make_message("order.created", {"id": 501})
print("pha đơn", message["payload"]["order_id"])
