CREATE INDEX idx_orders_created_on ON orders (created_on);

EXPLAIN QUERY PLAN
SELECT * FROM orders WHERE strftime('%Y-%m', created_on) = '2026-03';
