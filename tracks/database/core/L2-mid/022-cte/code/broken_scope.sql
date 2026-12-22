WITH seller_totals AS (
    SELECT seller, SUM(amount) AS total FROM sales GROUP BY seller
)
SELECT COUNT(*) AS sellers FROM seller_totals;

SELECT MAX(total) FROM seller_totals;
