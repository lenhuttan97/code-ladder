CREATE TABLE products (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    price INTEGER NOT NULL,
    stock INTEGER NOT NULL DEFAULT 0
);
INSERT INTO products (name, price, stock) VALUES
    ('Bút', 5000, 100),
    ('Vở', 12000, 0),
    ('Thước', 8000, 20),
    ('Vở', 15000, 7);
