SELECT customer FROM orders WHERE COUNT(*) > 1 GROUP BY customer;
