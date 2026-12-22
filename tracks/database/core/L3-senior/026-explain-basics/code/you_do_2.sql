CREATE INDEX idx_orders_customer ON orders (customer_id);
EXPLAIN QUERY PLAN SELECT id FROM orders WHERE customer_id = 7 OR status = 'pending';
CREATE INDEX idx_orders_status ON orders (status);
EXPLAIN QUERY PLAN SELECT id FROM orders WHERE customer_id = 7 OR status = 'pending';
