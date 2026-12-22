SELECT seller, total
FROM (SELECT seller, SUM(amount) AS total FROM sales GROUP BY seller)
WHERE total > (
    SELECT AVG(total)
    FROM (SELECT seller, SUM(amount) AS total FROM sales GROUP BY seller)
)
ORDER BY total DESC;
