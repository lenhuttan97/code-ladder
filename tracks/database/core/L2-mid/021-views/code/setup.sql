CREATE TABLE customers (id INTEGER PRIMARY KEY, name TEXT NOT NULL, phone TEXT NOT NULL);
CREATE TABLE orders (
    id INTEGER PRIMARY KEY,
    customer_id INTEGER NOT NULL REFERENCES customers (id),
    status TEXT NOT NULL
);
CREATE TABLE order_items (
    order_id INTEGER NOT NULL REFERENCES orders (id),
    product TEXT NOT NULL,
    quantity INTEGER NOT NULL,
    unit_price INTEGER NOT NULL,
    PRIMARY KEY (order_id, product)
);
INSERT INTO customers VALUES (1, 'Lan', '0901234567'), (2, 'Minh', '0907654321');
INSERT INTO orders VALUES (1, 1, 'paid'), (2, 2, 'paid'), (3, 1, 'cancelled');
INSERT INTO order_items VALUES
    (1, 'Vở', 5, 10000), (1, 'Bút bi', 2, 5000), (2, 'Vở', 1, 10000), (3, 'Bóng', 1, 90000);
