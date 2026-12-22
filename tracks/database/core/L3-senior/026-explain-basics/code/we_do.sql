EXPLAIN QUERY PLAN
SELECT id, total FROM orders WHERE status = 'pending' ORDER BY created_on LIMIT 10;

CREATE INDEX idx_orders_status_date ON orders (status, created_on);

EXPLAIN QUERY PLAN
SELECT id, total FROM orders WHERE status = 'pending' ORDER BY created_on LIMIT 10;
