SELECT id, shop, amount,
       ROUND(100.0 * amount / SUM(amount) OVER (PARTITION BY shop), 1) AS percent
FROM sales
ORDER BY id;
