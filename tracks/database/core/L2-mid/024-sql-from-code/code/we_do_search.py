from shop_db import open_db


def search_by_name(conn, keyword, limit=10):
    return conn.execute(
        "SELECT name FROM users WHERE name LIKE ? ORDER BY name LIMIT ?",
        (f"%{keyword}%", limit),
    ).fetchall()


conn = open_db()
print(search_by_name(conn, "n"))
print(search_by_name(conn, "n", limit=1))
print(search_by_name(conn, "' OR 1=1 --"))
conn.close()
