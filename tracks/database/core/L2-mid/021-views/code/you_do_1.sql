CREATE VIEW product_sales AS
SELECT order_items.product, SUM(order_items.quantity) AS sold
FROM order_items
JOIN orders ON orders.id = order_items.order_id
WHERE orders.status = 'paid'
GROUP BY order_items.product;

SELECT product, sold FROM product_sales ORDER BY sold DESC;
