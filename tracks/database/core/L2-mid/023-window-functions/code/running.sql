SELECT id, sold_on, amount,
       SUM(amount) OVER (ORDER BY sold_on, id) AS running_total
FROM sales
WHERE shop = 'Huế'
ORDER BY sold_on, id;
