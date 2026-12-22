CREATE TABLE customers (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    city TEXT NOT NULL
);
CREATE TABLE orders (
    id INTEGER PRIMARY KEY,
    customer_id INTEGER NOT NULL,
    total INTEGER NOT NULL,
    ordered_on TEXT NOT NULL
);
CREATE TABLE order_items (
    order_id INTEGER NOT NULL,
    product TEXT NOT NULL,
    quantity INTEGER NOT NULL
);
INSERT INTO customers (id, name, city) VALUES (1, 'Lan', 'Huế'), (2, 'Minh', 'Vinh'), (3, 'Hoa', 'Huế');
INSERT INTO orders (id, customer_id, total, ordered_on) VALUES
    (101, 1, 50000, '2026-03-01'),
    (102, 2, 20000, '2026-03-02'),
    (103, 1, 70000, '2026-03-05');
INSERT INTO order_items (order_id, product, quantity) VALUES
    (101, 'Bút', 4),
    (102, 'Vở', 2),
    (103, 'Cặp', 1);
