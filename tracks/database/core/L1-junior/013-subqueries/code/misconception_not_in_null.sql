INSERT INTO order_items (order_id, product_id, quantity) VALUES (4, NULL, 1);
SELECT name FROM products WHERE id NOT IN (SELECT product_id FROM order_items);
