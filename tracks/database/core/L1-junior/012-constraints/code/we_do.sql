CREATE TABLE reviews (
    id INTEGER PRIMARY KEY,
    customer_id INTEGER REFERENCES customers (id) ON DELETE SET NULL,
    product TEXT NOT NULL,
    stars INTEGER NOT NULL CHECK (stars BETWEEN 1 AND 5),
    UNIQUE (customer_id, product)
);
INSERT INTO customers (id, name, email) VALUES (2, 'Minh', 'minh@example.com');
INSERT INTO reviews (customer_id, product, stars) VALUES (2, 'Bút', 4);
DELETE FROM customers WHERE id = 2;
SELECT customer_id, product, stars FROM reviews;
