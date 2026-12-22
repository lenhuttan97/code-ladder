def make_key(message):
    return f"{message['order_id']}:{message['action']}"


pay = {"order_id": 7, "action": "pay", "sent_at": "10:00"}
pay_again = {"order_id": 7, "action": "pay", "sent_at": "10:05"}
refund = {"order_id": 7, "action": "refund", "sent_at": "10:06"}
print(make_key(pay) == make_key(pay_again), make_key(pay) == make_key(refund))
