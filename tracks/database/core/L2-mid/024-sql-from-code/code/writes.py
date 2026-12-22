from shop_db import open_db

conn = open_db()

with conn:
    cursor = conn.execute(
        "INSERT INTO users (name, email) VALUES (:name, :email)",
        {"name": "O'Brien", "email": "obrien@example.com"},
    )
print("new id:", cursor.lastrowid)

try:
    with conn:
        conn.execute("UPDATE users SET name = ? WHERE id = ?", ("Tên mới", 1))
        conn.execute("INSERT INTO users (name, email) VALUES (?, ?)", ("Giả", "lan@example.com"))
except conn.IntegrityError as error:
    print("rolled back:", error)

print(conn.execute("SELECT id, name FROM users ORDER BY id").fetchall())
conn.close()
