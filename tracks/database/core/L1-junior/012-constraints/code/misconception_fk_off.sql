PRAGMA foreign_keys = OFF;
INSERT INTO orders (id, customer_id) VALUES (102, 999);
SELECT id, customer_id FROM orders WHERE id = 102;
