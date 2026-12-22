SELECT name, price
FROM products
WHERE price > (SELECT AVG(price) FROM products);

SELECT name
FROM products
WHERE id IN (SELECT product_id FROM order_items)
ORDER BY id;

SELECT p.name AS never_sold
FROM products AS p
WHERE NOT EXISTS (SELECT 1 FROM order_items AS i WHERE i.product_id = p.id);

SELECT AVG(order_total) AS avg_order
FROM (
    SELECT i.order_id, SUM(i.quantity * p.price) AS order_total
    FROM order_items AS i
    JOIN products AS p ON p.id = i.product_id
    GROUP BY i.order_id
) AS totals;
