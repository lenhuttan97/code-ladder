import sqlite3

conn = sqlite3.connect(":memory:")
conn.executescript("""
CREATE TABLE products (id INTEGER PRIMARY KEY, name TEXT NOT NULL);
CREATE TABLE orders (id INTEGER PRIMARY KEY, customer TEXT NOT NULL);
CREATE TABLE order_items (
    order_id INTEGER NOT NULL REFERENCES orders (id),
    product_id INTEGER NOT NULL REFERENCES products (id),
    quantity INTEGER NOT NULL,
    PRIMARY KEY (order_id, product_id)
);
INSERT INTO products VALUES (1, 'Tea'), (2, 'Coffee');
INSERT INTO orders VALUES (101, 'Lan'), (102, 'Minh');
INSERT INTO order_items VALUES (101, 1, 2), (101, 2, 1), (102, 1, 5);
""")

print("Q1", conn.execute("""
    SELECT o.customer, p.name, i.quantity
    FROM orders AS o
    JOIN order_items AS i ON i.order_id = o.id
    JOIN products AS p ON p.id = i.product_id
    WHERE o.id = 101 ORDER BY p.id
""").fetchall())

print("Q2", conn.execute("""
    SELECT p.name, SUM(i.quantity)
    FROM order_items AS i JOIN products AS p ON p.id = i.product_id
    GROUP BY p.id ORDER BY p.id
""").fetchall())

conn.execute("UPDATE products SET name = 'Green tea' WHERE id = 1")
print("Q3 rows changed:", conn.execute("SELECT changes()").fetchone()[0])
