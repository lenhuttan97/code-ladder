SELECT city, MAX(total) AS largest, MIN(total) AS smallest
FROM orders
GROUP BY city
ORDER BY city;
