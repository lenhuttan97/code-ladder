INSERT INTO products (name, price) VALUES ('Vở', 12000), ('Bút', 5000);
CREATE TABLE price_list (label TEXT NOT NULL, price INTEGER NOT NULL);
INSERT INTO price_list (label, price)
SELECT name, price FROM products WHERE price >= 10000;
SELECT label, price FROM price_list;
