CREATE TABLE products (id INTEGER PRIMARY KEY, name TEXT NOT NULL, price INTEGER NOT NULL);
CREATE TABLE order_items (order_id INTEGER NOT NULL, product_id INTEGER, quantity INTEGER NOT NULL);
INSERT INTO products VALUES (1, 'Bút', 5000), (2, 'Vở', 12000), (3, 'Cặp', 250000), (4, 'Thước', 8000);
INSERT INTO order_items VALUES (1, 1, 2), (1, 3, 1), (2, 1, 5), (3, 2, 3);
