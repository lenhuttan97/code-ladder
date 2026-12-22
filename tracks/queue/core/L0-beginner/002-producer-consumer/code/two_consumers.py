from simple_queue import connect, receive, send

db = connect()
for number in range(1, 6):
    send(db, "photos", f"anh-{number}.jpg")

workers = {"A": connect(), "B": connect()}
for turn in range(3):
    for name, connection in workers.items():
        print(name, "nhận", receive(connection, "photos"))
