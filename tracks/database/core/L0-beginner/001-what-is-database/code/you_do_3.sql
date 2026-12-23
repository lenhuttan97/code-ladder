CREATE TABLE orders (
    id INTEGER,
    customer TEXT,
    item TEXT,
    total INTEGER
);
INSERT INTO orders VALUES (1, 'Lan', 'Trà sữa', 35000);
INSERT INTO orders VALUES (2, 'Minh', 'Cà phê', 25000);
SELECT * FROM orders;
