import sqlite3


def connect(path="queue.db"):
    db = sqlite3.connect(path, autocommit=True)
    db.execute(
        "CREATE TABLE IF NOT EXISTS messages ("
        "id INTEGER PRIMARY KEY AUTOINCREMENT, queue TEXT NOT NULL, body TEXT NOT NULL)"
    )
    return db


def send(db, queue, body):
    db.execute("INSERT INTO messages (queue, body) VALUES (?, ?)", (queue, body))


def receive(db, queue):
    """Take the oldest message out of the queue; None when it is empty."""
    rows = db.execute(
        "DELETE FROM messages WHERE id = "
        "(SELECT id FROM messages WHERE queue = ? ORDER BY id LIMIT 1) "
        "RETURNING body",
        (queue,),
    ).fetchall()
    return rows[0][0] if rows else None
