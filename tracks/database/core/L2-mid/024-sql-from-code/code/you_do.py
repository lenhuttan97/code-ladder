"""Solutions for the three exercises."""

SORT_COLUMNS = {"name": "name", "email": "email"}


def rename_user(conn, user_id, new_name):
    """Exercise 1: return True only when a user was changed."""
    with conn:
        cursor = conn.execute("UPDATE users SET name = ? WHERE id = ?", (new_name, user_id))
    return cursor.rowcount == 1


def find_by_ids(conn, ids):
    """Exercise 2: one placeholder per value."""
    if not ids:
        return []
    placeholders = ", ".join("?" for _ in ids)
    sql = f"SELECT id, name FROM users WHERE id IN ({placeholders}) ORDER BY id"
    return conn.execute(sql, list(ids)).fetchall()


def list_users(conn, sort_by):
    """Exercise 3: a column name cannot be a parameter, so use an allowlist."""
    if sort_by not in SORT_COLUMNS:
        raise ValueError(f"cannot sort by {sort_by!r}")
    return conn.execute(f"SELECT name FROM users ORDER BY {SORT_COLUMNS[sort_by]}").fetchall()
