SELECT c.name, o.total
FROM orders AS o
JOIN customers AS c ON c.id = o.customer_id
WHERE o.total > 40000
ORDER BY o.ordered_on DESC;
