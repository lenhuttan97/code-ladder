SELECT c.name, COUNT(o.id) AS orders, COALESCE(SUM(o.total), 0) AS spent
FROM customers AS c
LEFT JOIN orders AS o ON o.customer = c.name
GROUP BY c.name
ORDER BY spent DESC, c.name;
