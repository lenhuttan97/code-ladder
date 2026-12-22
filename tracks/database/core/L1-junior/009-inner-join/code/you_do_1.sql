SELECT o.id, c.city
FROM orders AS o
JOIN customers AS c ON c.id = o.customer_id
ORDER BY o.id;
