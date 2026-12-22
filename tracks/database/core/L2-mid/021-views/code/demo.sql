CREATE VIEW order_totals AS
SELECT orders.id AS order_id,
       orders.customer_id,
       orders.status,
       SUM(order_items.quantity * order_items.unit_price) AS total
FROM orders
JOIN order_items ON order_items.order_id = orders.id
GROUP BY orders.id;

SELECT order_id, total FROM order_totals WHERE status = 'paid';

SELECT customers.name, SUM(order_totals.total) AS spent
FROM order_totals
JOIN customers ON customers.id = order_totals.customer_id
WHERE order_totals.status = 'paid'
GROUP BY customers.id
ORDER BY spent DESC;
