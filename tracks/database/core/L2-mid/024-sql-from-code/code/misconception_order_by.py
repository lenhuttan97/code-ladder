from shop_db import open_db

conn = open_db()
print(conn.execute("SELECT name FROM users ORDER BY ?", ("email",)).fetchall())
print(conn.execute("SELECT name FROM users ORDER BY email").fetchall())
conn.close()
