CREATE INDEX idx_customers_city ON customers (city);
CREATE INDEX idx_orders_customer ON orders (customer_id);

EXPLAIN QUERY PLAN
SELECT c.name, o.id, o.total
FROM customers AS c
JOIN orders AS o ON o.customer_id = c.id
WHERE c.city = 'Hue'
ORDER BY o.total DESC;
