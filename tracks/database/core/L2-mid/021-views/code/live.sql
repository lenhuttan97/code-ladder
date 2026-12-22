CREATE VIEW paid_orders AS SELECT id, customer_id FROM orders WHERE status = 'paid';

SELECT COUNT(*) AS before_update FROM paid_orders;
UPDATE orders SET status = 'paid' WHERE id = 3;
SELECT COUNT(*) AS after_update FROM paid_orders;
