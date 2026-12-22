SELECT o.id AS order_id, c.name, o.total
FROM orders AS o
JOIN customers AS c ON c.id = o.customer_id
ORDER BY o.total DESC;

SELECT c.name, o.ordered_on
FROM orders AS o
JOIN customers AS c ON c.id = o.customer_id
WHERE c.city = 'Huế'
ORDER BY o.ordered_on;
