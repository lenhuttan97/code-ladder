CREATE INDEX idx_orders_customer_total ON orders (customer_id, total);
EXPLAIN QUERY PLAN SELECT SUM(total) FROM orders WHERE customer_id = 7;
EXPLAIN QUERY PLAN SELECT SUM(total) FROM orders WHERE customer_id + 0 = 7;
