SELECT DISTINCT order_id
FROM order_items
WHERE product_id = (SELECT id FROM products WHERE name = 'Bút')
ORDER BY order_id;
