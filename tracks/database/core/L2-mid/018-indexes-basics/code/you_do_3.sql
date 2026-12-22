CREATE INDEX idx_orders_created_on ON orders (created_on);

EXPLAIN QUERY PLAN
SELECT * FROM orders WHERE created_on >= '2026-03-01' AND created_on < '2026-04-01';
