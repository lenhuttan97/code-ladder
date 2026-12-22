"""Every transfer locks the accounts in the same order, so no cycle can form."""
import tempfile
import threading

from bank_db import add, balances, connect, create


def transfer(folder, source, target, amount):
    changes = {source: -amount, target: amount}
    conn = connect(folder, timeout=30)
    conn.execute("BEGIN")
    try:
        for name in sorted(changes):
            add(conn, name, changes[name])
        conn.execute("COMMIT")
    except Exception:
        conn.execute("ROLLBACK")
        raise
    finally:
        conn.close()


def run_many(folder, rounds):
    """Send money both ways at the same time; return the errors."""
    errors = []

    def worker(source, target, amount):
        for _ in range(rounds):
            try:
                transfer(folder, source, target, amount)
            except Exception as error:
                errors.append(error)

    threads = [
        threading.Thread(target=worker, args=("lan", "minh", 2)),
        threading.Thread(target=worker, args=("minh", "lan", 1)),
    ]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    return errors


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        create(folder)
        print("errors:", len(run_many(folder, 50)))
        print(balances(folder))
