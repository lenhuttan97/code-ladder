SELECT name FROM products WHERE id = (SELECT product_id FROM order_items ORDER BY product_id);
