CREATE INDEX idx_orders_customer_date ON orders (customer_id, created_on);

EXPLAIN QUERY PLAN
SELECT * FROM orders WHERE customer_id = 42 ORDER BY created_on DESC LIMIT 5;

EXPLAIN QUERY PLAN
SELECT * FROM orders WHERE created_on = '2026-03-01';
