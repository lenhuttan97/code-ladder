import sqlite3


def open_database():
    db = sqlite3.connect(":memory:", isolation_level=None)
    db.execute("CREATE TABLE wallets (owner TEXT PRIMARY KEY, balance INTEGER NOT NULL)")
    db.execute("CREATE TABLE processed (message_id TEXT PRIMARY KEY)")
    db.execute("INSERT INTO wallets VALUES ('Lan', 0)")
    return db


def balance(db):
    return db.execute("SELECT balance FROM wallets WHERE owner = 'Lan'").fetchone()[0]


def handle(db, message_id, amount, crash=False):
    """Apply the message once. Return False when it was already applied."""
    db.execute("BEGIN")
    try:
        added = db.execute("INSERT OR IGNORE INTO processed VALUES (?)", (message_id,)).rowcount
        if added == 0:
            db.execute("ROLLBACK")
            return False
        if crash:
            raise RuntimeError("mất điện")
        db.execute("UPDATE wallets SET balance = balance + ? WHERE owner = 'Lan'", (amount,))
        db.execute("COMMIT")
        return True
    except BaseException:
        db.execute("ROLLBACK")
        raise


if __name__ == "__main__":
    db = open_database()
    for message_id, amount in [("nap-1", 50), ("nap-1", 50), ("nap-2", 50)]:
        print(message_id, "đã cộng" if handle(db, message_id, amount) else "bỏ qua, đã làm rồi")
    print("Số dư:", balance(db))

    try:
        handle(db, "nap-3", 100, crash=True)
    except RuntimeError:
        print("Chết giữa chừng, số dư:", balance(db))
    print("Giao lại:", handle(db, "nap-3", 100), "- số dư:", balance(db))
