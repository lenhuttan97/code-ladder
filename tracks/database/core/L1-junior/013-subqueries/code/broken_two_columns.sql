SELECT name FROM products WHERE id IN (SELECT order_id, product_id FROM order_items);
