from simple_queue import connect, receive, send

db = connect()
for order in ["trà", "cà phê", "nước cam"]:
    send(db, "kitchen", order)

while (order := receive(db, "kitchen")) is not None:
    print("pha", order)
print("hết đơn")
