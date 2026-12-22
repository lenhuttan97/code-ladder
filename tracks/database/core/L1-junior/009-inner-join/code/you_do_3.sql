SELECT i.product
FROM order_items AS i
JOIN orders AS o ON o.id = i.order_id
JOIN customers AS c ON c.id = o.customer_id
WHERE c.name = 'Lan'
ORDER BY i.product;
