CREATE INDEX idx_orders_status_date ON orders (status, created_on);

EXPLAIN QUERY PLAN
SELECT id FROM orders WHERE status = 'pending' ORDER BY created_on;
