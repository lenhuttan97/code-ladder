CREATE TABLE products (id INTEGER PRIMARY KEY, name TEXT NOT NULL, price INTEGER NOT NULL);
INSERT INTO products (name, price) VALUES ('Bút', 5000), ('Tẩy', 'ba nghìn');
SELECT name, price, typeof(price) AS type FROM products;
SELECT name FROM products WHERE name LIKE 'b%';
