CREATE TABLE orders (
    id INTEGER PRIMARY KEY,
    customer TEXT,
    quantity INTEGER,
    unit_price INTEGER
);
INSERT INTO orders VALUES (1, 'Lan', 2, 35000);
INSERT INTO orders VALUES (2, 'Minh', 1, 25000);
INSERT INTO orders VALUES (3, 'Lan', 3, 30000);
SELECT DISTINCT customer FROM orders;
SELECT id, quantity * unit_price AS total FROM orders;
