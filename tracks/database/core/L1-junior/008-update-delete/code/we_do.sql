BEGIN;
UPDATE products SET price = 4500;
SELECT COUNT(*) AS changed FROM products WHERE price = 4500;
ROLLBACK;

UPDATE products SET price = 4500 WHERE id = 1;
SELECT id, price FROM products ORDER BY id;
