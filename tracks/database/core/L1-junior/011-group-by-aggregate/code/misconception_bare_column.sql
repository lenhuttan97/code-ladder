SELECT city, customer, SUM(total) AS revenue
FROM orders
GROUP BY city
ORDER BY city;
