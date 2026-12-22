SELECT seller, amount
FROM sales
WHERE ROW_NUMBER() OVER (ORDER BY amount DESC) = 1;
