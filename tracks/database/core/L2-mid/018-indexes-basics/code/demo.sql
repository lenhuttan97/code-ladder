EXPLAIN QUERY PLAN SELECT * FROM orders WHERE customer_id = 42;

CREATE INDEX idx_orders_customer ON orders (customer_id);

EXPLAIN QUERY PLAN SELECT * FROM orders WHERE customer_id = 42;

SELECT COUNT(*) AS order_count FROM orders WHERE customer_id = 42;
