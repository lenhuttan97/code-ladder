CREATE TABLE products (id INTEGER PRIMARY KEY, stock INTEGER NOT NULL CHECK (stock >= 0));
CREATE TABLE orders (id INTEGER PRIMARY KEY, product_id INTEGER NOT NULL, quantity INTEGER NOT NULL);
INSERT INTO products VALUES (1, 10);

BEGIN;
INSERT INTO orders VALUES (1, 1, 3);
UPDATE products SET stock = stock - 3 WHERE id = 1;
COMMIT;

SELECT products.stock, orders.quantity
FROM orders
JOIN products ON products.id = orders.product_id;
