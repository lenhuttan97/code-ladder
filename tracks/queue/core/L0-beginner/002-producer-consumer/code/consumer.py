from simple_queue import connect, receive

db = connect()
while True:
    email = receive(db, "welcome_email")
    if email is None:
        print("hàng đợi trống, dừng")
        break
    print("gửi thư chào tới", email)
