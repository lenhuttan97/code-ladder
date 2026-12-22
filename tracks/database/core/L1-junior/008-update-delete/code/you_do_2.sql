UPDATE products SET price = price - price / 10 WHERE price >= 10000;
SELECT id, price FROM products WHERE price >= 10000 ORDER BY id;
