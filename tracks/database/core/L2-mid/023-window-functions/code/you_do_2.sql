WITH ranked AS (
    SELECT shop, seller, amount,
           RANK() OVER (PARTITION BY shop ORDER BY amount DESC) AS position
    FROM sales
)
SELECT shop, seller, amount
FROM ranked
WHERE position = 1
ORDER BY amount DESC, seller;
