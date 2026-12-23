CREATE TABLE products (
    id INTEGER PRIMARY KEY,
    name TEXT,
    price INTEGER,
    category TEXT
);
INSERT INTO products VALUES (1, 'Máy tính', 15000000, 'Điện tử');
INSERT INTO products VALUES (2, 'Chuột', 250000, 'Điện tử');
INSERT INTO products VALUES (3, 'Ghế', 900000, 'Nội thất');
SELECT name, price / 1000 AS price_thousand FROM products;
