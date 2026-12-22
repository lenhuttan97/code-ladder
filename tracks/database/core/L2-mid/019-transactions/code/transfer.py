"""Transfer money so that both updates happen, or neither does."""
import sqlite3


def open_bank():
    # isolation_level=None: only our own BEGIN starts a transaction.
    conn = sqlite3.connect(":memory:", isolation_level=None)
    with open("setup.sql", encoding="utf-8") as f:
        conn.executescript(f.read())
    return conn


def transfer(conn, from_id, to_id, amount):
    if amount <= 0:
        raise ValueError("amount must be positive")
    conn.execute("BEGIN IMMEDIATE")
    try:
        for account_id, change in ((to_id, amount), (from_id, -amount)):
            cursor = conn.execute(
                "UPDATE accounts SET balance = balance + ? WHERE id = ?", (change, account_id)
            )
            if cursor.rowcount != 1:
                raise LookupError(f"account {account_id} not found")
        conn.execute("COMMIT")
    except Exception:
        conn.execute("ROLLBACK")
        raise


def balances(conn):
    return [row[0] for row in conn.execute("SELECT balance FROM accounts ORDER BY id")]


if __name__ == "__main__":
    bank = open_bank()
    transfer(bank, 1, 2, 200)
    print("after 200:", balances(bank))
    for args in ((1, 2, 9999), (1, 99, 50)):
        try:
            transfer(bank, *args)
        except (sqlite3.IntegrityError, LookupError) as error:
            print("rejected:", error)
        print("balances:", balances(bank))
