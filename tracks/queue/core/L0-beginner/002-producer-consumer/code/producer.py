from simple_queue import connect, send

db = connect()
for email in ["an@example.com", "binh@example.com", "chi@example.com"]:
    send(db, "welcome_email", email)
    print("đã gửi vào hàng đợi:", email)
