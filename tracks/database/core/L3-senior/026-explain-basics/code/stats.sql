CREATE INDEX idx_orders_date ON orders (created_on);
CREATE INDEX idx_orders_status ON orders (status);

EXPLAIN QUERY PLAN
SELECT * FROM orders WHERE status = 'done' AND created_on = '2026-03-01';

ANALYZE;

SELECT idx, stat FROM sqlite_stat1 WHERE tbl = 'orders' ORDER BY idx;

EXPLAIN QUERY PLAN
SELECT * FROM orders WHERE status = 'done' AND created_on = '2026-03-01';
