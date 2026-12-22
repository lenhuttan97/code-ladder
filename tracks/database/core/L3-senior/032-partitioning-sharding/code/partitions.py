"""Range partitioning by month, done by hand: one table per month."""
import sqlite3

MONTHS = ("2026_01", "2026_02", "2026_03")


def partition_of(created_on):
    """'2026-02-14' -> 'orders_2026_02'. Unknown months are refused."""
    month = created_on[:7].replace("-", "_")
    if month not in MONTHS:
        raise ValueError(f"no partition for {created_on}")
    return f"orders_{month}"


def create():
    conn = sqlite3.connect(":memory:")
    for month in MONTHS:
        conn.execute(f"CREATE TABLE orders_{month} (id INTEGER, created_on TEXT, total INTEGER)")
    return conn


def insert(conn, order_id, created_on, total):
    conn.execute(f"INSERT INTO {partition_of(created_on)} VALUES (?, ?, ?)", (order_id, created_on, total))


def total_between(conn, first_day, last_day):
    """Read only the partitions that can hold matching rows. Return (total, tables read)."""
    wanted = [m for m in MONTHS if first_day[:7] <= m.replace("_", "-") <= last_day[:7]]
    total = 0
    for month in wanted:
        total += conn.execute(
            f"SELECT COALESCE(SUM(total), 0) FROM orders_{month} WHERE created_on BETWEEN ? AND ?",
            (first_day, last_day),
        ).fetchone()[0]
    return total, len(wanted)


if __name__ == "__main__":
    conn = create()
    for order_id in range(1, 91):
        month, day = divmod(order_id - 1, 30)
        insert(conn, order_id, f"2026-{month + 1:02d}-{day % 28 + 1:02d}", 10)
    print("February:", total_between(conn, "2026-02-01", "2026-02-28"))
    print("quarter :", total_between(conn, "2026-01-01", "2026-03-31"))
    conn.execute("DROP TABLE orders_2026_01")
    print("January removed with one DROP TABLE")
