from simple_queue import connect, receive, send

db = connect()
for number in range(1, 5):
    send(db, "numbers", str(number))

total = 0
while (body := receive(db, "numbers")) is not None:
    total += int(body)
print("tổng", total)
