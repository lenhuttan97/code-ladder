EXPLAIN QUERY PLAN
SELECT name FROM customers WHERE id = 7
UNION ALL
SELECT status FROM orders WHERE customer_id = 7;

EXPLAIN QUERY PLAN
SELECT name,
       (SELECT COUNT(*) FROM orders AS o WHERE o.customer_id = c.id) AS order_count
FROM customers AS c;
