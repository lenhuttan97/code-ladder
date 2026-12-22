SELECT status FROM orders WHERE id = 101;

SELECT COUNT(*) AS items_before FROM order_items;
DELETE FROM orders WHERE id = 101;
SELECT COUNT(*) AS items_after FROM order_items;

DELETE FROM customers WHERE id = 1;
SELECT COUNT(*) AS customers_left FROM customers;
