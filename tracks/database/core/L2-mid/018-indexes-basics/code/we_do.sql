EXPLAIN QUERY PLAN SELECT id FROM orders WHERE created_on = '2026-03-01';

CREATE INDEX idx_orders_created_on ON orders (created_on);

EXPLAIN QUERY PLAN SELECT id FROM orders WHERE created_on = '2026-03-01';
