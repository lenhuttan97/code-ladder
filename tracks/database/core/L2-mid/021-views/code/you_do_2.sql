CREATE VIEW customer_order_counts AS
SELECT customers.id, customers.name, COUNT(orders.id) AS order_count
FROM customers
LEFT JOIN orders ON orders.customer_id = customers.id
GROUP BY customers.id;

INSERT INTO customers VALUES (3, 'Hoa', '0900000003');
SELECT name, order_count FROM customer_order_counts ORDER BY id;
