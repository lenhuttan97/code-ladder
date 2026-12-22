import sqlite3

from estimate import table_bytes

ROWS = 100_000
conn = sqlite3.connect(":memory:")
conn.execute("""CREATE TABLE orders (
    id INTEGER PRIMARY KEY, customer_id INTEGER NOT NULL, status TEXT NOT NULL,
    created_at TEXT NOT NULL, address TEXT NOT NULL, total INTEGER NOT NULL)""")
conn.executemany("INSERT INTO orders VALUES (?, ?, ?, ?, ?, ?)", (
    (n, n % 5000, "done", "2026-01-01T10:00:00", "12 Tran Phu, Hue" + "." * (n % 40), n % 900_000)
    for n in range(1, ROWS + 1)))


def database_bytes():
    pages = conn.execute("PRAGMA page_count").fetchone()[0]
    return pages * conn.execute("PRAGMA page_size").fetchone()[0]


table = database_bytes()
conn.execute("CREATE INDEX idx_orders_customer ON orders (customer_id)")
index = database_bytes() - table

print(f"guess:    {table_bytes(ROWS, 200) / ROWS:.0f} bytes per row, pages included")
print(f"measured: {table / ROWS:.0f} bytes per row, index {index / ROWS:.0f} bytes per row")
