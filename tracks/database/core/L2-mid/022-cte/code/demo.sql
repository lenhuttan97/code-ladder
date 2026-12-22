WITH seller_totals AS (
    SELECT seller, SUM(amount) AS total
    FROM sales
    GROUP BY seller
),
average AS (
    SELECT AVG(total) AS value FROM seller_totals
)
SELECT seller_totals.seller, seller_totals.total
FROM seller_totals
CROSS JOIN average
WHERE seller_totals.total > average.value
ORDER BY seller_totals.total DESC;
