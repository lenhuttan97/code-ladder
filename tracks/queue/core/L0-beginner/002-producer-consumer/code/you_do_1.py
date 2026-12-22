from simple_queue import connect, receive, send

db = connect()
send(db, "kitchen", "trà")
send(db, "cashier", "in hóa đơn")
send(db, "kitchen", "cà phê")

print(receive(db, "cashier"))
print(receive(db, "cashier"))
print(receive(db, "kitchen"))
