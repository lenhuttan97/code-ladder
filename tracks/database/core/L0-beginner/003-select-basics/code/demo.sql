CREATE TABLE products (
    id INTEGER PRIMARY KEY,
    name TEXT,
    price INTEGER,
    category TEXT
);
INSERT INTO products VALUES (1, 'Máy tính', 15000000, 'Điện tử');
INSERT INTO products VALUES (2, 'Chuột', 250000, 'Điện tử');
INSERT INTO products VALUES (3, 'Ghế', 900000, 'Nội thất');
SELECT * FROM products;
SELECT name, price FROM products;
SELECT category FROM products;
SELECT DISTINCT category FROM products;
SELECT name, price - 50000 AS sale_price FROM products;
SELECT name, price FROM products;
