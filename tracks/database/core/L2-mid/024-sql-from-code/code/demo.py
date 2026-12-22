from shop_db import open_db


def find_user(conn, email):
    return conn.execute(
        "SELECT name, email FROM users WHERE email = ?", (email,)
    ).fetchall()


conn = open_db()
print(find_user(conn, "lan@example.com"))
print(find_user(conn, "' OR '1'='1"))
conn.close()
