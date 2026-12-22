PRAGMA foreign_keys = ON;

CREATE TABLE customers (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    phone TEXT NOT NULL
);
CREATE TABLE categories (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL UNIQUE,
    shelf TEXT NOT NULL
);
CREATE TABLE products (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    category_id INTEGER NOT NULL REFERENCES categories (id)
);
CREATE TABLE orders (
    id INTEGER PRIMARY KEY,
    customer_id INTEGER NOT NULL REFERENCES customers (id)
);
CREATE TABLE order_items (
    order_id INTEGER NOT NULL REFERENCES orders (id),
    product_id INTEGER NOT NULL REFERENCES products (id),
    quantity INTEGER NOT NULL CHECK (quantity > 0),
    PRIMARY KEY (order_id, product_id)
);

INSERT INTO customers VALUES (1, 'Lan', '0901'), (2, 'Minh', '0902');
INSERT INTO categories VALUES (1, 'Văn phòng phẩm', 'Kệ A'), (2, 'Thể thao', 'Kệ B');
INSERT INTO products VALUES (1, 'Bút bi', 1), (2, 'Vở', 1), (3, 'Bóng', 2);
INSERT INTO orders VALUES (1, 1), (2, 2), (3, 1);
INSERT INTO order_items VALUES (1, 1, 3), (1, 2, 5), (2, 1, 1), (3, 3, 1);

UPDATE customers SET phone = '0999' WHERE id = 1;

SELECT orders.id AS order_id, customers.name, customers.phone,
       products.name AS product, categories.shelf, order_items.quantity
FROM order_items
JOIN orders ON orders.id = order_items.order_id
JOIN customers ON customers.id = orders.customer_id
JOIN products ON products.id = order_items.product_id
JOIN categories ON categories.id = products.category_id
ORDER BY orders.id, products.id;
