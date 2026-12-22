import logging
import sqlite3
import sys

from pipeline import run

logging.basicConfig(stream=sys.stdout, level=logging.INFO, format="%(levelname)s %(message)s")
conn = sqlite3.connect(":memory:")
for attempt in (1, 2):
    print("run", attempt)
    run("sales.csv", conn)
print(conn.execute("SELECT product, SUM(quantity * price) FROM sales GROUP BY product ORDER BY product").fetchall())
conn.close()
