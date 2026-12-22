CREATE VIEW paid_orders AS SELECT id, customer_id FROM orders WHERE status = 'paid';
UPDATE paid_orders SET customer_id = 2 WHERE id = 1;
