SELECT c.name, COUNT(*) AS wrong, COUNT(o.id) AS correct
FROM customers AS c
LEFT JOIN orders AS o ON o.customer_id = c.id
WHERE c.name = 'Hoa'
GROUP BY c.id;
