WITH ranked AS (
    SELECT shop, seller, amount,
           ROW_NUMBER() OVER (PARTITION BY shop ORDER BY amount DESC, id) AS position
    FROM sales
)
SELECT shop, seller, amount
FROM ranked
WHERE position = 1
ORDER BY amount DESC;
