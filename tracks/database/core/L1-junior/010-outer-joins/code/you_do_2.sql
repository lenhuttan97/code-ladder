SELECT o.id, COALESCE(c.name, 'Khách lạ') AS name
FROM orders AS o
LEFT JOIN customers AS c ON c.id = o.customer_id
ORDER BY o.id;
