from simple_queue import connect, send

db = connect()
send(db, "welcome_email", "an@example.com")

for attempt in range(2):
    row = db.execute("SELECT body FROM messages WHERE queue = 'welcome_email' ORDER BY id LIMIT 1").fetchone()
    print("gửi thư chào tới", row[0])
