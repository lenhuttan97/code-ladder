SELECT customer
FROM orders
GROUP BY customer
HAVING COUNT(*) >= 2
ORDER BY customer;
