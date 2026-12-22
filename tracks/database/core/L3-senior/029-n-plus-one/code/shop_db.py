"""Sample shop and a query log that works like the SQL log of an ORM."""
import sqlite3


def open_db(customer_count=5):
    conn = sqlite3.connect(":memory:")
    conn.executescript("""
        CREATE TABLE customers (id INTEGER PRIMARY KEY, name TEXT NOT NULL);
        CREATE TABLE orders (
            id INTEGER PRIMARY KEY,
            customer_id INTEGER NOT NULL REFERENCES customers (id),
            total INTEGER NOT NULL
        );
        CREATE INDEX idx_orders_customer ON orders (customer_id);
    """)
    with conn:
        for customer_id in range(1, customer_count + 1):
            conn.execute("INSERT INTO customers VALUES (?, ?)", (customer_id, f"C{customer_id}"))
            # The last customer has no order.
            if customer_id < customer_count:
                conn.executemany(
                    "INSERT INTO orders (customer_id, total) VALUES (?, ?)",
                    [(customer_id, customer_id * 10), (customer_id, 5)],
                )
    return conn


def record_queries(conn):
    """Return a list that receives every SQL statement run from now on."""
    log = []
    conn.set_trace_callback(log.append)
    return log
