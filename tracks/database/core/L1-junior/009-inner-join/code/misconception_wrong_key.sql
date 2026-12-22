SELECT orders.id, customers.name
FROM orders
JOIN customers ON customers.id = orders.id - 100
ORDER BY orders.id;
