import sqlite3

conn = sqlite3.connect(":memory:", isolation_level=None)
conn.execute("CREATE TABLE accounts (name TEXT PRIMARY KEY, balance INTEGER NOT NULL)")
conn.execute("INSERT INTO accounts VALUES ('Lan', 100), ('Minh', 0)")


def transfer(use_transaction):
    if use_transaction:
        conn.execute("BEGIN")
    try:
        conn.execute("UPDATE accounts SET balance = balance - 30 WHERE name = 'Lan'")
        raise RuntimeError("power cut")
    except RuntimeError:
        if use_transaction:
            conn.execute("ROLLBACK")


def total():
    return conn.execute("SELECT SUM(balance) FROM accounts").fetchone()[0]


transfer(use_transaction=True)
print("with a transaction, total:", total())
transfer(use_transaction=False)
print("without a transaction, total:", total())
