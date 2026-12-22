CREATE TABLE customers (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL
);
CREATE TABLE orders (
    id INTEGER PRIMARY KEY,
    customer_id INTEGER NOT NULL,
    total INTEGER NOT NULL
);
INSERT INTO customers (id, name) VALUES (1, 'Lan'), (2, 'Minh'), (3, 'Hoa');
INSERT INTO orders (id, customer_id, total) VALUES
    (101, 1, 50000),
    (102, 2, 20000),
    (103, 1, 70000),
    (104, 9, 40000);
