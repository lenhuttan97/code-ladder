from simple_queue import connect, receive

db = connect()
email = receive(db, "welcome_email")
print("gửi thư chào tới", email.lower())
