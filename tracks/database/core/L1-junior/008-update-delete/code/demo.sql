SELECT id, name, price FROM products WHERE name = 'Vở';
UPDATE products SET price = price + 1000 WHERE id = 4;
SELECT id, name, price FROM products WHERE id = 4;

SELECT id, name FROM products WHERE stock = 0;
DELETE FROM products WHERE stock = 0;
SELECT COUNT(*) AS remaining FROM products;
