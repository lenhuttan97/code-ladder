WITH big_sales AS (
    SELECT seller, amount FROM sales WHERE amount >= 300
)
SELECT seller, COUNT(*) AS big_sale_count
FROM big_sales
GROUP BY seller
ORDER BY seller;
