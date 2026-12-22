SELECT name, (SELECT MAX(price) FROM products) - price AS gap
FROM products
ORDER BY id;
