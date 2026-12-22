SELECT id, sold_on, amount,
       amount - LAG(amount) OVER (ORDER BY sold_on, id) AS change
FROM sales
WHERE shop = 'Huế'
ORDER BY sold_on, id;
