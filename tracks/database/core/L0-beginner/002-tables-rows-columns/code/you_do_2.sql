CREATE TABLE products (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    price INTEGER NOT NULL,
    weight_kg REAL
);
INSERT INTO products VALUES (1, 'Máy tính', 15000000, 1.4);
INSERT INTO products VALUES (2, 'Chuột', 250000, 0.1);
SELECT * FROM products;
