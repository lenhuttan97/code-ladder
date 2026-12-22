SELECT city, COUNT(DISTINCT customer) AS customers
FROM orders
GROUP BY city
ORDER BY city;
