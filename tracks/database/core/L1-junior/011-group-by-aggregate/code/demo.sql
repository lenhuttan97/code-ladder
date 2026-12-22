SELECT COUNT(*) AS orders, SUM(total) AS revenue, AVG(rating) AS avg_rating
FROM orders;

SELECT city, COUNT(*) AS orders, SUM(total) AS revenue
FROM orders
GROUP BY city
ORDER BY revenue DESC;

SELECT customer, SUM(total) AS spent
FROM orders
WHERE total >= 20000
GROUP BY customer
HAVING SUM(total) > 25000
ORDER BY spent DESC;
