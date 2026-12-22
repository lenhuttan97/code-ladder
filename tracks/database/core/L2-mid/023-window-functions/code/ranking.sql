SELECT seller, amount,
       ROW_NUMBER() OVER (ORDER BY amount DESC, id) AS row_num,
       RANK()       OVER (ORDER BY amount DESC) AS rank_num,
       DENSE_RANK() OVER (ORDER BY amount DESC) AS dense_num
FROM sales
WHERE shop = 'Huế'
ORDER BY row_num;
