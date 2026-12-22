CREATE TABLE favorites (
    customer_id INTEGER NOT NULL REFERENCES customers (id) ON DELETE CASCADE,
    product TEXT NOT NULL,
    PRIMARY KEY (customer_id, product)
);
INSERT INTO customers (id, name, email) VALUES (3, 'Hoa', 'hoa@example.com');
INSERT INTO favorites VALUES (3, 'Bút'), (3, 'Vở');
DELETE FROM customers WHERE id = 3;
SELECT COUNT(*) AS remaining FROM favorites;
