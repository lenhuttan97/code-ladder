INSERT INTO products (name, price, stock) VALUES ('Bút', 5000, 100);
INSERT INTO products (name, price) VALUES ('Vở', 12000);
INSERT INTO products (name, price, stock) VALUES
    ('Thước', 8000, 20),
    ('Tẩy', 3000, 50);
SELECT id, name, price, stock FROM products ORDER BY id;

INSERT INTO products (name, price) VALUES ('Cặp', 250000) RETURNING id;
