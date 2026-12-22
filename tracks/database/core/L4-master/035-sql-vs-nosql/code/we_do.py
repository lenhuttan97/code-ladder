import sqlite3

conn = sqlite3.connect(":memory:")
conn.execute("CREATE TABLE products (id INTEGER PRIMARY KEY, name TEXT NOT NULL, details TEXT NOT NULL)")
conn.executemany("INSERT INTO products VALUES (?, ?, ?)", [
    (1, "Tea", '{"weight_g": 100, "origin": "Thai Nguyen"}'),
    (2, "T-shirt", '{"size": "M", "color": "blue"}'),
])
conn.execute("CREATE INDEX idx_products_color ON products (details ->> 'color')")

query = "SELECT name FROM products WHERE details ->> 'color' = 'blue'"
print(conn.execute(query).fetchall())
print(conn.execute("EXPLAIN QUERY PLAN " + query).fetchall()[0][3])
