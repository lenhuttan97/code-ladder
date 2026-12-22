SELECT c.name, i.product, i.quantity
FROM order_items AS i
JOIN orders AS o ON o.id = i.order_id
JOIN customers AS c ON c.id = o.customer_id
WHERE i.quantity >= 2
ORDER BY c.name, i.product;
