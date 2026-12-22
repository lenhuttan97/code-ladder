import sqlite3

from shop_db import open_db

conn = open_db()
try:
    conn.execute("SELECT name FROM users WHERE email = '?'", ("lan@example.com",))
except sqlite3.ProgrammingError as error:
    print("ERROR:", error)
conn.close()
