SELECT c.name, o.id AS order_id
FROM customers AS c
FULL JOIN orders AS o ON o.customer_id = c.id
WHERE c.id IS NULL OR o.id IS NULL
ORDER BY o.id;
