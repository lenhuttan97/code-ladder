import sqlite3
import tempfile
from collections import Counter
from pathlib import Path

PAGE_TYPES = {2: "inner index", 5: "inner table", 10: "leaf index", 13: "leaf table"}

with tempfile.TemporaryDirectory() as folder:
    path = Path(folder) / "shop.db"
    conn = sqlite3.connect(path)
    conn.execute("PRAGMA page_size = 4096")
    conn.execute("CREATE TABLE orders (id INTEGER PRIMARY KEY, note TEXT NOT NULL)")
    conn.executemany("INSERT INTO orders VALUES (?, ?)", ((n, "x" * 80) for n in range(1, 100_001)))
    conn.commit()
    conn.close()

    data = path.read_bytes()

page_size = int.from_bytes(data[16:18], "big")
print("page size:", page_size)
print("pages:", len(data) // page_size)

counts = Counter()
for start in range(page_size, len(data), page_size):
    counts[PAGE_TYPES[data[start]]] += 1
for name, count in sorted(counts.items()):
    print(f"{name}: {count}")
print("rows per leaf:", 100_000 // counts["leaf table"])
print("leaves per inner page:", round(counts["leaf table"] / counts["inner table"]))
