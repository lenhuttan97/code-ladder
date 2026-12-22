SELECT shop, SUM(amount) AS shop_total
FROM sales
GROUP BY shop;

SELECT id, shop, amount, SUM(amount) OVER (PARTITION BY shop) AS shop_total
FROM sales
ORDER BY id;
