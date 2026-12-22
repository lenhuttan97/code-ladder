SELECT p.name, SUM(i.quantity) AS sold
FROM order_items AS i
JOIN products AS p ON p.id = i.product_id
GROUP BY p.id
HAVING SUM(i.quantity) > (
    SELECT AVG(sold)
    FROM (SELECT SUM(quantity) AS sold FROM order_items GROUP BY product_id) AS per_product
);
