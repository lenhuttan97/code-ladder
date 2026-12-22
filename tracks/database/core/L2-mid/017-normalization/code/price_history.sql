CREATE TABLE products (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    price INTEGER NOT NULL
);
CREATE TABLE order_items (
    order_id INTEGER NOT NULL,
    product_id INTEGER NOT NULL REFERENCES products (id),
    quantity INTEGER NOT NULL,
    unit_price INTEGER NOT NULL,
    PRIMARY KEY (order_id, product_id)
);
INSERT INTO products VALUES (1, 'Vở', 10000);
INSERT INTO order_items VALUES (1, 1, 5, 10000);

UPDATE products SET price = 12000 WHERE id = 1;

SELECT order_items.quantity * products.price AS total_from_products,
       order_items.quantity * order_items.unit_price AS total_from_order
FROM order_items
JOIN products ON products.id = order_items.product_id;
