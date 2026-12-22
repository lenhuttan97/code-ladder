from simple_queue import connect, receive, send

db = connect()
send(db, "welcome_email", "an@example.com")
print(receive(db, "welcome_emails"))
