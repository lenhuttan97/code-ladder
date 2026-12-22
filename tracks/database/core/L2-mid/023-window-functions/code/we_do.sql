SELECT id, shop, sold_on, amount,
       SUM(amount) OVER (PARTITION BY shop ORDER BY sold_on, id) AS running_total
FROM sales
ORDER BY shop, sold_on, id;
