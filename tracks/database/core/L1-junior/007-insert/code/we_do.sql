CREATE TABLE archived_products (name TEXT NOT NULL, price INTEGER NOT NULL);
INSERT INTO products (name, price, stock) VALUES
    ('Bút', 5000, 100),
    ('Mực', 15000, 0),
    ('Phấn', 2000, 0);

INSERT INTO archived_products (name, price)
SELECT name, price FROM products WHERE stock = 0;
SELECT name, price FROM archived_products ORDER BY name;
