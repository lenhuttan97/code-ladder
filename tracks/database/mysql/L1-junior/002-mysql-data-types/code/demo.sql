CREATE TABLE products (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    price DECIMAL(12, 2) NOT NULL,
    active BOOLEAN NOT NULL DEFAULT TRUE
);
INSERT INTO products (name, price) VALUES ('Trà', 0.10), ('Bánh', 0.20);
SELECT LAST_INSERT_ID() AS last_id;
INSERT INTO products (name, price) VALUES ('Kẹo', 1.999);
SELECT * FROM products;
SELECT SUM(price) AS exact, 0.1E0 + 0.2E0 AS approximate FROM products WHERE id <= 2;
