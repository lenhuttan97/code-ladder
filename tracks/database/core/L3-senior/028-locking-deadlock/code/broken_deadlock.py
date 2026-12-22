"""Two transfers in opposite directions, each locking its source account first."""
import sqlite3
import tempfile
import threading

from bank_db import add, balances, connect, create


def transfer(folder, source, target, amount, both_hold_one, timeout, log):
    conn = connect(folder, timeout)
    conn.execute("BEGIN")
    try:
        add(conn, source, -amount)
        both_hold_one.wait()
        add(conn, target, amount)
        conn.execute("COMMIT")
        log.append(f"{source} -> {target}: committed")
    except sqlite3.OperationalError as error:
        conn.execute("ROLLBACK")
        log.append(f"{source} -> {target}: {error}, rolled back")
    finally:
        conn.close()


with tempfile.TemporaryDirectory() as folder:
    create(folder)
    both_hold_one, log = threading.Barrier(2), []
    # Different timeouts: exactly one side gives up, the other one gets the lock.
    threads = [
        threading.Thread(target=transfer, args=(folder, "lan", "minh", 200, both_hold_one, 0.3, log)),
        threading.Thread(target=transfer, args=(folder, "minh", "lan", 50, both_hold_one, 10, log)),
    ]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    print("\n".join(log))
    print(balances(folder))
