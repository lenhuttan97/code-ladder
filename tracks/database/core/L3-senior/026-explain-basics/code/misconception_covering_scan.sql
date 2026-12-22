CREATE INDEX idx_orders_date ON orders (created_on);

EXPLAIN QUERY PLAN SELECT COUNT(*) FROM orders WHERE substr(created_on, 1, 7) = '2026-03';
